"""Local synthetic import, review and release workflow. No network or publication."""
import json
from contextlib import contextmanager
from staging import (_collect, _read_claim, _snapshot, _encode, digest, require,
                     identifier, verify_artifacts, stage)

@contextmanager
def transaction(db, name):
    db.execute('SAVEPOINT '+name)
    try:
        yield
    except BaseException:
        db.execute('ROLLBACK TO SAVEPOINT '+name)
        raise
    finally:
        db.execute('RELEASE SAVEPOINT '+name)

def prepare_review(db, edition, claim_id, revision, *, artifacts):
    """Return canonical review content, including the full premise closure."""
    with transaction(db,'prepare_review'):
        claims = _collect(db,edition,[(claim_id,revision)],explicit=False)
        require(verify_artifacts(*_encode(edition,'review',claims),artifacts),
                'artifact verification failed')
        return _snapshot(edition,(claim_id,revision),claims)

def record_review(db, edition, claim_id, revision, review_id, decision, reviewer, reviewed_at,
                  *, expected_sha256, artifacts):
    """Bind a human decision to exactly the inspected snapshot."""
    require(identifier(review_id) and decision in ('approved','rejected')
            and isinstance(reviewer,str) and reviewer.strip()
            and isinstance(reviewed_at,str) and reviewed_at.strip(), 'invalid review')
    with transaction(db,'record_review'):
        snapshot = prepare_review(db,edition,claim_id,revision,artifacts=artifacts)
        require(digest(snapshot)==expected_sha256,'review content changed')
        db.execute('INSERT INTO bound_review VALUES (?,?,?,?,?,?,?,?,?)',
                   (edition,claim_id,revision,review_id,decision,reviewer,reviewed_at,snapshot,expected_sha256))

def import_candidates(db, payload, manifest, *, artifacts):
    """Import verified synthetic records as candidates, never as approvals.

    Existing records must agree exactly; the import is atomic and idempotent.
    """
    require(verify_artifacts(payload,manifest,artifacts),'invalid import')
    data=json.loads(payload)
    edition=data['edition']
    def insert_exact(table, columns, values, key_count):
        keys=columns[:key_count]
        existing=db.execute('SELECT '+','.join(columns)+' FROM '+table+' WHERE '+
                            ' AND '.join(k+'=?' for k in keys),values[:key_count]).fetchone()
        if existing is None:
            db.execute('INSERT INTO '+table+' ('+','.join(columns)+') VALUES ('+
                       ','.join('?' for _ in values)+')',values)
        else:
            require(existing==tuple(values),'conflicting '+table+' record')
    with transaction(db,'import_candidates'):
        insert_exact('edition',('id','client_version'),(edition,'synthetic'),1)
        for c in data['claims']:
            # Do not silently change evidence or premise links of an existing revision.
            if db.execute('SELECT 1 FROM claim WHERE edition_id=? AND id=? AND revision=?',
                          (edition,c['id'],c['revision'])).fetchone():
                require(_read_claim(db,edition,c['id'],c['revision'])==c,'conflicting existing claim')
            insert_exact('symbol',('edition_id','id','native_name'),(edition,c['symbol_id'],c['native_name']),2)
            insert_exact('claim',('edition_id','id','revision','symbol_id','statement','kind','units','conditions','derivation','supersedes'),
                         (edition,c['id'],c['revision'],c['symbol_id'],c['statement'],c['kind'],c['units'],
                          c['conditions'],c['derivation'],c['revision']-1 if c['revision']>1 else None),3)
            for e in c['evidence']:
                insert_exact('artifact',('edition_id','id','variant','sha256'),(edition,e['artifact_id'],e['variant'],e['sha256']),2)
                insert_exact('evidence',('edition_id','id','artifact_id','line_start','line_end','rights'),
                             (edition,e['id'],e['artifact_id'],e['line_start'],e['line_end'],'approved_metadata'),2)
                insert_exact('claim_evidence',('edition_id','claim_id','revision','evidence_id'),
                             (edition,c['id'],c['revision'],e['id']),4)
        for c in data['claims']:
            for p in c['premises']:
                insert_exact('claim_premise',('edition_id','claim_id','revision','premise_id','premise_revision'),
                             (edition,c['id'],c['revision'],p['id'],p['revision']),5)
        # Detect extra existing edges, superseded claims and other conflicts.
        keys=[(c['id'],c['revision']) for c in data['claims']]
        require(_collect(db,edition,keys)==data['claims'],'conflicting imported dependencies')

def record_release(db, edition, release, selection, *, artifacts):
    """Persist a verified synthetic staging release, immutable by edition and ID."""
    with transaction(db,'record_release'):
        payload, manifest=stage(db,edition,release,selection,artifacts=artifacts)
        old=db.execute('SELECT payload,manifest FROM staged_release WHERE edition_id=? AND id=?',
                       (edition,release)).fetchone()
        require(old is None or old==(payload,manifest),'release ID already bound to different bytes')
        require(db.execute('SELECT 1 FROM release_manifest WHERE edition_id=? AND id=?',
                           (edition,release)).fetchone() is None,'legacy release ID already exists')
        if old is None:
            db.execute('INSERT INTO staged_release VALUES (?,?,?,?)',(edition,release,payload,manifest))
        return payload,manifest
