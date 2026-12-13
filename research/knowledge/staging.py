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

def stage(db, edition, release, selection):
    """Explicit (claim ID, revision) allowlist. Caller must own a read snapshot.

    Derived claims fail closed until structured premise dependencies exist.
    Only synthetic editions are supported by this prototype.
    """
    require(identifier(edition) and identifier(release), 'invalid identifier')
    require(bool(selection), 'empty selection')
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

def verify(payload,manifest):
    """Validate manifest integrity and exact envelope; not semantic approval."""
    try:
        p,m=json.loads(payload),json.loads(manifest)
        return (canonical(p)==payload and canonical(m)==manifest
                and set(p)=={'schema_version','edition','release','fixture','claims'}
                and set(m)=={'schema_version','edition','release','fixture','payload_sha256','claim_count'}
                and p['schema_version']==m['schema_version']==1
                and p['fixture'] is m['fixture'] is True
                and p['edition']==m['edition'] and p['release']==m['release']
                and isinstance(p['claims'],list) and len(p['claims'])==m['claim_count']
                and m['payload_sha256']==digest(payload))
    except (ValueError,TypeError,KeyError):
        return False
