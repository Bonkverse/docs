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
        return payload, manifest
    finally:
        db.execute('RELEASE SAVEPOINT knowledge_stage')

def _stage(db, edition, release, selection):
    """Explicit (claim ID, revision) allowlist. Executed inside a read snapshot.

    Derived claims fail closed until structured premise dependencies exist.
    Only synthetic editions are supported by this prototype.
    """
    require(identifier(edition) and identifier(release), 'invalid identifier')
    require(isinstance(selection, (list, tuple)) and bool(selection), 'empty or invalid selection')
    require(all(isinstance(item, (tuple, list)) and len(item)==2
                and identifier(item[0]) and type(item[1]) is int and item[1]>0
                for item in selection), 'invalid selection')
    keys = [tuple(item) for item in selection]
    require(len(set(keys))==len(keys), 'duplicate selection')
    require(db.execute('PRAGMA foreign_key_check').fetchone() is None,
            'invalid database references')
    version = db.execute('SELECT client_version FROM edition WHERE id=?',(edition,)).fetchone()
    require(version is not None and version[0]=='synthetic', 'synthetic edition required')
    claims = []
    for cid, rev in sorted(keys):
        row = db.execute("""SELECT c.symbol_id,s.native_name,c.statement,c.kind,c.units,c.conditions
            FROM claim c JOIN symbol s ON s.edition_id=c.edition_id AND s.id=c.symbol_id
            WHERE c.edition_id=? AND c.id=? AND c.revision=?""",(edition,cid,rev)).fetchone()
        require(row is not None, 'missing claim or symbol')
        symbol, native, statement, kind, units, conditions = row
        require(kind=='observed', 'only observed claims supported')
        require(all(isinstance(x,str) and x.strip() for x in (symbol,native,statement,conditions)),
                'missing claim fields')
        require(units is None or isinstance(units,str), 'invalid units')
        latest = db.execute('SELECT max(revision) FROM claim WHERE edition_id=? AND id=?',(edition,cid)).fetchone()[0]
        require(latest==rev, 'superseded claim')
        reviews = db.execute('SELECT decision FROM review WHERE edition_id=? AND claim_id=? AND revision=?',(edition,cid,rev)).fetchall()
        require(bool(reviews) and all(x[0]=='approved' for x in reviews), 'claim not approved or disputed')
        rows = db.execute("""SELECT e.id,a.id,a.variant,a.sha256,e.line_start,e.line_end,e.rights
            FROM claim_evidence ce JOIN evidence e ON e.edition_id=ce.edition_id AND e.id=ce.evidence_id
            JOIN artifact a ON a.edition_id=e.edition_id AND a.id=e.artifact_id
            WHERE ce.edition_id=? AND ce.claim_id=? AND ce.revision=? ORDER BY e.id""",(edition,cid,rev)).fetchall()
        require(bool(rows), 'missing evidence')
        evidence=[]
        for eid, aid, variant, sha, start, end, rights in rows:
            require(rights=='approved_metadata', 'restricted evidence')
            require(identifier(eid) and identifier(aid) and identifier(variant)
                    and isinstance(sha,str) and re.fullmatch(r'[0-9a-f]{64}',sha)
                    and type(start) is int and type(end) is int and 0<start<=end, 'invalid evidence')
            evidence.append(dict(id=eid,artifact_id=aid,variant=variant,sha256=sha,line_start=start,line_end=end))
        claims.append(dict(id=cid,revision=rev,symbol_id=symbol,native_name=native,
                           statement=statement,kind=kind,units=units,conditions=conditions,evidence=evidence))
    payload=canonical(dict(schema_version=1,edition=edition,release=release,fixture=True,claims=claims))
    manifest=canonical(dict(schema_version=1,edition=edition,release=release,fixture=True,
                            payload_sha256=digest(payload),claim_count=len(claims)))
    return payload,manifest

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
        if not _fields(claim, 'id revision symbol_id native_name statement kind units conditions evidence'):
            return False
        if not (identifier(claim['id']) and _positive(claim['revision'])
                and identifier(claim['symbol_id']) and claim['kind'] == 'observed'
                and all(_nonempty(claim[k]) for k in ('native_name', 'statement', 'conditions'))
                and (claim['units'] is None or _nonempty(claim['units']))):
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
    return claim_ids == sorted(set(claim_ids))

def verify(payload, manifest):
    """Check canonical bytes, strict v1 fixture schema and checksum; not approval."""
    try:
        if type(payload) is not bytes or type(manifest) is not bytes:
            return False
        p, m = json.loads(payload), json.loads(manifest)
        return (_fields(p, 'schema_version edition release fixture claims')
                and _fields(m, 'schema_version edition release fixture payload_sha256 claim_count')
                and type(p['schema_version']) is type(m['schema_version']) is int
                and p['schema_version'] == m['schema_version'] == 1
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
