"""Fail-closed synthetic staging export; not a publication command."""
import hashlib
import json
import re

def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True,
                       separators=(',', ':'), allow_nan=False) + '\n').encode()

def digest(value):
    return hashlib.sha256(value).hexdigest()

def require(condition, message):
    if not condition:
        raise ValueError(message)

def identifier(value):
    return isinstance(value, str) and re.fullmatch(r'[a-zA-Z0-9_.-]+', value) is not None

def stage(db, edition, release, selection, *, artifacts):
    """Stage against one SQLite snapshot and explicitly supplied source bytes."""
    db.execute('SAVEPOINT knowledge_stage')
    try:
        payload, manifest = _stage(db, edition, release, selection)
        require(verify(payload, manifest), 'invalid staged schema')
        require(verify_artifacts(payload, manifest, artifacts), 'artifact verification failed')
        previous = db.execute('SELECT payload,manifest FROM staged_release WHERE edition_id=? AND id=?',
                              (edition,release)).fetchone()
        require(previous is None or previous==(payload,manifest),'release ID already bound to different bytes')
        require(db.execute('SELECT 1 FROM release_manifest WHERE edition_id=? AND id=?',
                           (edition,release)).fetchone() is None,'legacy release ID already exists')
        return payload, manifest
    finally:
        db.execute('RELEASE SAVEPOINT knowledge_stage')

def _read_claim(db, edition, cid, rev):
    row = db.execute("""SELECT c.symbol_id,s.native_name,c.statement,c.kind,c.units,c.conditions,c.derivation
        FROM claim c JOIN symbol s ON s.edition_id=c.edition_id AND s.id=c.symbol_id
        WHERE c.edition_id=? AND c.id=? AND c.revision=?""",(edition,cid,rev)).fetchone()
    require(row is not None, 'missing claim or symbol')
    symbol, native, statement, kind, units, conditions, derivation = row
    require(kind in ('observed','derived'), 'unsupported claim kind')
    latest = db.execute('SELECT max(revision) FROM claim WHERE edition_id=? AND id=?',(edition,cid)).fetchone()[0]
    require(latest==rev, 'superseded claim')
    rows = db.execute("""SELECT e.id,a.id,a.variant,a.sha256,e.line_start,e.line_end,e.rights
        FROM claim_evidence ce JOIN evidence e ON e.edition_id=ce.edition_id AND e.id=ce.evidence_id
        JOIN artifact a ON a.edition_id=e.edition_id AND a.id=e.artifact_id
        WHERE ce.edition_id=? AND ce.claim_id=? AND ce.revision=? ORDER BY e.id""",(edition,cid,rev)).fetchall()
    require(bool(rows), 'missing evidence')
    evidence=[]
    for eid, aid, variant, sha, start, end, rights in rows:
        require(rights=='approved_metadata', 'restricted evidence')
        evidence.append(dict(id=eid,artifact_id=aid,variant=variant,sha256=sha,line_start=start,line_end=end))
    premises = [dict(id=p,revision=r) for p,r in db.execute(
        """SELECT premise_id,premise_revision FROM claim_premise
        WHERE edition_id=? AND claim_id=? AND revision=? ORDER BY premise_id,premise_revision""",(edition,cid,rev))]
    return dict(id=cid,revision=rev,symbol_id=symbol,native_name=native,statement=statement,
                kind=kind,units=units,conditions=conditions,evidence=evidence,derivation=derivation,premises=premises)

def _collect(db, edition, selection, *, explicit=True):
    require(identifier(edition), 'invalid edition')
    require(isinstance(selection,(list,tuple)) and bool(selection), 'empty or invalid selection')
    require(all(isinstance(i,(tuple,list)) and len(i)==2 and identifier(i[0]) and _positive(i[1])
                for i in selection), 'invalid selection')
    keys = [tuple(i) for i in selection]
    require(len(set(keys))==len(keys), 'duplicate selection')
    require(db.execute('PRAGMA foreign_key_check').fetchone() is None, 'invalid database references')
    version = db.execute('SELECT client_version FROM edition WHERE id=?',(edition,)).fetchone()
    require(version is not None and version[0]=='synthetic', 'synthetic edition required')
    records = {}
    visiting = set()
    def visit(key):
        require(key not in visiting, 'cyclic premises')
        if key in records:
            return
        visiting.add(key)
        claim = _read_claim(db,edition,*key)
        for premise in claim['premises']:
            dependency = (premise['id'],premise['revision'])
            require(not explicit or dependency in keys, 'missing selected premise')
            visit(dependency)
        visiting.remove(key)
        records[key] = claim
    for key in keys:
        visit(key)
    claims = [records[k] for k in sorted(records)]
    require(_validate_claims(claims), 'invalid claim schema or dependencies')
    return claims

def _snapshot(edition, root, claims):
    by_key = {(c['id'],c['revision']):c for c in claims}
    closure = set()
    def visit(key):
        if key in closure:
            return
        closure.add(key)
        for p in by_key[key]['premises']:
            visit((p['id'],p['revision']))
    visit(root)
    return canonical(dict(schema_version=2, edition=edition, root=list(root),
                          claims=[by_key[k] for k in sorted(closure)]))

def _encode(edition, release, claims):
    payload=canonical(dict(schema_version=2,edition=edition,release=release,fixture=True,claims=claims))
    manifest=canonical(dict(schema_version=2,edition=edition,release=release,fixture=True,
                            payload_sha256=digest(payload),claim_count=len(claims)))
    return payload,manifest

def _stage(db, edition, release, selection):
    require(identifier(release), 'invalid release')
    claims = _collect(db,edition,selection)
    for claim in claims:
        key = claim['id'],claim['revision']
        snapshot = _snapshot(edition,key,claims)
        rows = db.execute("""SELECT decision,snapshot,snapshot_sha256 FROM bound_review
            WHERE edition_id=? AND claim_id=? AND revision=?""",(edition,*key)).fetchall()
        # Unbound v1 approvals never authorize v2. Any rejection requires a new revision.
        rejected = db.execute("""SELECT 1 FROM review WHERE edition_id=? AND claim_id=?
            AND revision=? AND decision='rejected'""",(edition,*key)).fetchone()
        require(not rejected and rows and all(r[0]=='approved' for r in rows),
                'claim not approved or disputed')
        require(any(r[1]==snapshot and r[2]==digest(snapshot) for r in rows), 'stale review snapshot')
    return _encode(edition,release,claims)

def _fields(value, names):
    return type(value) is dict and set(value) == set(names.split())

def _positive(value):
    return type(value) is int and value > 0

def _nonempty(value):
    return isinstance(value, str) and bool(value.strip())

def _hash(value):
    return isinstance(value, str) and re.fullmatch(r'[0-9a-f]{64}', value) is not None

def _validate_claims(claims):
    if type(claims) is not list or not claims:
        return False
    claim_ids, symbols, evidence_index, artifacts = [], {}, {}, {}
    for claim in claims:
        if not _fields(claim, 'id revision symbol_id native_name statement kind units conditions evidence derivation premises'):
            return False
        if not (identifier(claim['id']) and _positive(claim['revision'])
                and identifier(claim['symbol_id']) and claim['kind'] in ('observed','derived')
                and all(_nonempty(claim[k]) for k in ('native_name', 'statement', 'conditions'))
                and (claim['units'] is None or _nonempty(claim['units']))):
            return False
        premises = claim['premises']
        if type(premises) is not list:
            return False
        if claim['kind']=='observed':
            if premises or claim['derivation'] is not None:
                return False
        elif not premises or not _nonempty(claim['derivation']):
            return False
        if any(not _fields(p,'id revision') or not identifier(p['id']) or not _positive(p['revision'])
               for p in premises):
            return False
        keys = [(p['id'],p['revision']) for p in premises]
        if keys != sorted(set(keys)):
            return False
        claim_ids.append(claim['id'])
        if symbols.setdefault(claim['symbol_id'], claim['native_name']) != claim['native_name']:
            return False
        evidence = claim['evidence']
        if type(evidence) is not list or not evidence:
            return False
        evidence_ids = []
        for item in evidence:
            if not _fields(item, 'id artifact_id variant sha256 line_start line_end'):
                return False
            if not (all(identifier(item[k]) for k in ('id', 'artifact_id', 'variant'))
                    and _hash(item['sha256']) and _positive(item['line_start'])
                    and _positive(item['line_end']) and item['line_start'] <= item['line_end']):
                return False
            evidence_ids.append(item['id'])
            if evidence_index.setdefault(item['id'], item) != item:
                return False
            fingerprint = (item['variant'], item['sha256'])
            if artifacts.setdefault(item['artifact_id'], fingerprint) != fingerprint:
                return False
        if evidence_ids != sorted(set(evidence_ids)):
            return False
    if claim_ids != sorted(set(claim_ids)):
        return False
    graph = {(c['id'],c['revision']):[(p['id'],p['revision']) for p in c['premises']] for c in claims}
    done, active = set(), set()
    def visit(key):
        if key in done:
            return True
        if key in active or key not in graph:
            return False
        active.add(key)
        if not all(visit(p) for p in graph[key]):
            return False
        active.remove(key)
        done.add(key)
        return True
    return all(visit(k) for k in graph)

def verify(payload, manifest):
    """Check canonical bytes, strict v2 fixture schema and checksum; not approval."""
    try:
        if type(payload) is not bytes or type(manifest) is not bytes:
            return False
        p, m = json.loads(payload), json.loads(manifest)
        return (_fields(p, 'schema_version edition release fixture claims')
                and _fields(m, 'schema_version edition release fixture payload_sha256 claim_count')
                and type(p['schema_version']) is type(m['schema_version']) is int
                and p['schema_version'] == m['schema_version'] == 2
                and p['fixture'] is m['fixture'] is True
                and identifier(p['edition']) and identifier(p['release'])
                and p['edition'] == m['edition'] and p['release'] == m['release']
                and _validate_claims(p['claims'])
                and _positive(m['claim_count']) and len(p['claims']) == m['claim_count']
                and m['payload_sha256'] == digest(payload)
                and canonical(p) == payload and canonical(m) == manifest)
    except (ValueError, TypeError, KeyError, RecursionError):
        return False

def verify_artifacts(payload, manifest, artifacts):
    """Verify exact referenced UTF-8 text bytes and inclusive line ranges.

    No file paths, source text or archive contents enter the export.
    """
    if not verify(payload, manifest) or type(artifacts) is not dict:
        return False
    refs = {}
    for claim in json.loads(payload)['claims']:
        for item in claim['evidence']:
            aid = item['artifact_id']
            if aid not in refs:
                source = artifacts.get(aid)
                if type(source) is not bytes or digest(source) != item['sha256']:
                    return False
                try:
                    # Normalize line separators for counting only, never for hashing.
                    lines = source.decode('utf-8').replace('\r\n', '\n').replace('\r', '\n')
                except UnicodeDecodeError:
                    return False
                refs[aid] = len(lines.split('\n'))
                if lines.endswith('\n'):
                    refs[aid] -= 1
                if not lines:
                    refs[aid] = 0
            if item['line_end'] > refs[aid]:
                return False
    return set(artifacts) == set(refs)
