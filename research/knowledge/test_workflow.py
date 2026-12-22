import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from knowledge import connect
from staging import stage, verify, canonical, digest
from workflow import prepare_review, record_review, import_candidates, record_release
import test_staging
from test_staging import SOURCE, approve


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        fixture=test_staging.StagingTests()
        fixture.setUp()
        self.addCleanup(fixture.doCleanups)
        self.db=fixture.db
        self.export=fixture.export
        self.artifacts={'a':SOURCE}

    def add_derived(self, cid='d', premise='c'):
        self.db.execute("INSERT INTO claim VALUES ('fixture',?,1,'s','derived fixture','derived','units','fixture only','synthetic derivation',NULL)",(cid,))
        self.db.execute("INSERT INTO claim_evidence VALUES ('fixture',?,1,'e')",(cid,))
        self.db.execute("INSERT INTO claim_premise VALUES ('fixture',?,1,?,1)",(cid,premise))

    def test_review_change_invalidates_and_requires_explicit_reapproval(self):
        old=self.export()
        old_snapshot=prepare_review(self.db,'fixture','c',1,artifacts=self.artifacts)
        self.db.execute("UPDATE evidence SET line_end=1")
        with self.assertRaisesRegex(ValueError,'stale review'): self.export()
        with self.assertRaisesRegex(ValueError,'review content changed'):
            record_review(self.db,'fixture','c',1,'new','approved','reviewer','date',
                          expected_sha256=digest(old_snapshot),artifacts=self.artifacts)
        approve(self.db,rid='new')
        self.assertNotEqual(old,self.export())
        self.assertEqual(self.db.execute('SELECT count(*) FROM bound_review').fetchone()[0],2)

    def test_review_immutable_even_replace(self):
        for sql in ('UPDATE bound_review SET reviewer=\'changed\'',
                    'DELETE FROM bound_review',
                    'INSERT OR REPLACE INTO bound_review SELECT * FROM bound_review'):
            with self.subTest(sql=sql),self.assertRaises(sqlite3.IntegrityError):
                self.db.execute(sql)

    def test_rejection_requires_new_revision(self):
        approve(self.db,rid='rejected',decision='rejected')
        approve(self.db,rid='new')
        with self.assertRaisesRegex(ValueError,'disputed'): self.export()

    def test_derived_with_complete_reviewed_premises(self):
        self.add_derived()
        approve(self.db,'d')
        payload,manifest=stage(self.db,'fixture','r1',[('d',1),('c',1)],artifacts=self.artifacts)
        self.assertTrue(verify(payload,manifest))
        self.assertEqual(json.loads(payload)['claims'][1]['premises'],[{'id':'c','revision':1}])
        with self.assertRaisesRegex(ValueError,'missing selected premise'):
            stage(self.db,'fixture','r1',[('d',1)],artifacts=self.artifacts)

    def test_derived_unapproved_premise(self):
        self.add_derived()
        approve(self.db,'d')
        approve(self.db,rid='rejected',decision='rejected')
        with self.assertRaisesRegex(ValueError,'disputed'):
            stage(self.db,'fixture','r1',[('d',1),('c',1)],artifacts=self.artifacts)

    def test_transitive_premise_changes_invalidate_derived(self):
        self.add_derived()
        approve(self.db,'d')
        self.add_derived('z','d')
        approve(self.db,'z')
        self.db.execute("INSERT INTO symbol VALUES ('fixture','s2','different')")
        self.db.execute("UPDATE symbol SET native_name='changed' WHERE id='s'")
        approve(self.db,rid='new')
        approve(self.db,'d',rid='new')
        with self.assertRaisesRegex(ValueError,'stale review'):
            stage(self.db,'fixture','r1',[('z',1),('d',1),('c',1)],artifacts=self.artifacts)

    def test_cycle_fails(self):
        self.add_derived()
        self.add_derived('z','d')
        self.db.execute("INSERT INTO claim_premise VALUES ('fixture','d',1,'z',1)")
        with self.assertRaisesRegex(ValueError,'cyclic'):
            prepare_review(self.db,'fixture','z',1,artifacts=self.artifacts)

    def test_superseded_premise_fails(self):
        self.add_derived()
        approve(self.db,'d')
        self.db.execute("INSERT INTO claim VALUES ('fixture','c',2,'s','new','observed',NULL,'fixture only',NULL,1)")
        with self.assertRaisesRegex(ValueError,'superseded'):
            stage(self.db,'fixture','r1',[('d',1),('c',1)],artifacts=self.artifacts)

    def test_import_does_not_transfer_approval_and_is_idempotent(self):
        self.add_derived()
        approve(self.db,'d')
        keys=[('c',1),('d',1)]
        payload,manifest=stage(self.db,'fixture','r1',keys,artifacts=self.artifacts)
        target=connect(':memory:')
        self.addCleanup(target.close)
        for _ in range(2):
            import_candidates(target,payload,manifest,artifacts=self.artifacts)
        self.assertEqual(target.execute('SELECT count(*) FROM bound_review').fetchone()[0],0)
        with self.assertRaisesRegex(ValueError,'not approved'):
            stage(target,'fixture','r1',keys,artifacts=self.artifacts)
        approve(target)
        approve(target,'d')
        self.assertEqual((payload,manifest),stage(target,'fixture','r1',keys,artifacts=self.artifacts))

    def test_import_atomic_on_conflict(self):
        payload,manifest=self.export()
        data=json.loads(payload)
        extra=dict(data['claims'][0],id='a',statement='new candidate')
        data['claims'].insert(0,extra)
        data['claims'][1]['statement']='conflicting'
        raw=canonical(data)
        m=json.loads(manifest)
        m.update(payload_sha256=digest(raw),claim_count=2)
        with self.assertRaisesRegex(ValueError,'conflicting existing claim'):
            import_candidates(self.db,raw,canonical(m),artifacts=self.artifacts)
        self.assertIsNone(self.db.execute("SELECT 1 FROM claim WHERE id='a'").fetchone())

    def test_release_immutable_and_idempotent(self):
        args=('fixture','release',[('c',1)])
        first=record_release(self.db,*args,artifacts=self.artifacts)
        self.assertEqual(first,record_release(self.db,*args,artifacts=self.artifacts))
        for sql in ('DELETE FROM staged_release','UPDATE staged_release SET payload=\'x\'',
                    'INSERT OR REPLACE INTO staged_release SELECT * FROM staged_release'):
            with self.assertRaises(sqlite3.IntegrityError): self.db.execute(sql)
        self.db.execute("UPDATE evidence SET line_end=1")
        approve(self.db,rid='new')
        with self.assertRaisesRegex(ValueError,'already bound'):
            record_release(self.db,*args,artifacts=self.artifacts)
        self.assertEqual(first,self.db.execute('SELECT payload,manifest FROM staged_release').fetchone())

    def test_v1_migration_preserves_legacy_but_requires_reapproval(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'v1.sqlite'
            db=sqlite3.connect(path)
            db.executescript(Path(__file__).with_name('schema.sql').read_text())
            db.executescript("""
            INSERT INTO edition VALUES ('fixture','synthetic');
            INSERT INTO symbol VALUES ('fixture','s','native_fixture');
            INSERT INTO claim VALUES ('fixture','c',1,'s','synthetic','observed',NULL,'fixture only',NULL,NULL);
            INSERT INTO artifact VALUES ('fixture','a','native','aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa');
            INSERT INTO evidence VALUES ('fixture','e','a',1,2,'approved_metadata');
            INSERT INTO claim_evidence VALUES ('fixture','c',1,'e');
            INSERT INTO review VALUES ('fixture','c',1,'legacy','approved','reviewer','date');
            """)
            db.execute('UPDATE artifact SET sha256=?',(digest(SOURCE),))
            db.commit()
            db.close()
            migrated=connect(path)
            try:
                self.assertEqual(migrated.execute('PRAGMA user_version').fetchone()[0],2)
                self.assertEqual(migrated.execute('SELECT count(*) FROM review').fetchone()[0],1)
                with self.assertRaisesRegex(ValueError,'not approved'):
                    stage(migrated,'fixture','r1',[('c',1)],artifacts=self.artifacts)
                approve(migrated)
                self.assertTrue(verify(*stage(migrated,'fixture','r1',[('c',1)],artifacts=self.artifacts)))
            finally:
                migrated.close()

    def test_export_v1_rejected(self):
        p,m=map(json.loads,self.export())
        p['schema_version']=m['schema_version']=1
        raw=canonical(p);m['payload_sha256']=digest(raw)
        self.assertFalse(verify(raw,canonical(m)))

    def test_registered_release_backup_contains_review_and_payload(self):
        first=record_release(self.db,'fixture','release',[('c',1)],artifacts=self.artifacts)
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'restored.sqlite'
            target=sqlite3.connect(path)
            self.db.backup(target)
            target.close()
            restored=connect(path)
            try:
                self.assertEqual(first,restored.execute('SELECT payload,manifest FROM staged_release').fetchone())
                self.assertEqual(first,stage(restored,'fixture','release',[('c',1)],artifacts=self.artifacts))
                self.assertEqual(self.db.execute('SELECT snapshot,snapshot_sha256 FROM bound_review').fetchall(),
                                 restored.execute('SELECT snapshot,snapshot_sha256 FROM bound_review').fetchall())
            finally:
                restored.close()
