import json
import sqlite3
import tempfile
import unittest
from pathlib import Path

from knowledge import connect
from staging import canonical, digest, stage, verify, verify_artifacts
import test_staging
from test_staging import SOURCE, approve


class ValidationTests(unittest.TestCase):
    def setUp(self):
        fixture = test_staging.StagingTests()
        fixture.setUp()
        self.addCleanup(fixture.doCleanups)
        self.db = fixture.db
        self.export = fixture.export
        self.payload, self.manifest = self.export()

    def assert_invalid_mutation(self, change):
        payload = json.loads(self.payload)
        manifest = json.loads(self.manifest)
        change(payload, manifest)
        raw = canonical(payload)
        manifest['payload_sha256'] = digest(raw)
        self.assertFalse(verify(raw, canonical(manifest)))

    def test_nested_private_field_rejected_even_with_new_checksum(self):
        for target in ('claim', 'evidence'):
            with self.subTest(target=target):
                def change(p, m):
                    row = p['claims'][0]
                    if target == 'evidence':
                        row = row['evidence'][0]
                    row['private_notes'] = 'private'
                self.assert_invalid_mutation(change)

    def test_invalid_types(self):
        for field, value in [('revision', True), ('revision', 1.0), ('id', ''),
                             ('statement', ' '), ('units', []), ('kind', 'unknown'),
                             ('evidence', None)]:
            with self.subTest(field=field, value=value):
                self.assert_invalid_mutation(lambda p,m: p['claims'][0].update({field:value}))
        self.assert_invalid_mutation(lambda p,m: m.update(claim_count=True))
        self.assert_invalid_mutation(lambda p,m: (p.update(schema_version=True), m.update(schema_version=True)))

    def test_invalid_evidence(self):
        for field,value in [('line_start',0),('line_end',1.5),('line_end',0),
                            ('sha256','x'*64),('artifact_id','bad/path')]:
            with self.subTest(field=field):
                self.assert_invalid_mutation(lambda p,m: p['claims'][0]['evidence'][0].update({field:value}))

    def test_duplicate_claim_and_evidence(self):
        self.assert_invalid_mutation(lambda p,m: (p['claims'].append(p['claims'][0]),m.update(claim_count=2)))
        self.assert_invalid_mutation(lambda p,m: p['claims'][0]['evidence'].append(p['claims'][0]['evidence'][0]))

    def test_artifact_hash_and_missing_bytes(self):
        self.assertTrue(verify_artifacts(self.payload,self.manifest,{'a':SOURCE}))
        for artifacts in ({}, {'a':SOURCE+b'changed'}, {'a':SOURCE,'extra':b'x'}):
            with self.subTest(artifacts=artifacts):
                self.assertFalse(verify_artifacts(self.payload,self.manifest,artifacts))
                with self.assertRaisesRegex(ValueError,'artifact verification'):
                    stage(self.db,'fixture','r1',[('c',1)],artifacts=artifacts)

    def test_out_of_range_evidence(self):
        self.db.execute("UPDATE evidence SET line_end=3")
        with self.assertRaises(ValueError):
            self.export()

    def test_restore_byte_identical(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)/'backup.sqlite'
            with sqlite3.connect(path) as target:
                self.db.backup(target)
            target.close()
            restored = connect(path)
            try:
                self.assertEqual(restored.execute('PRAGMA integrity_check').fetchone(), ('ok',))
                self.assertEqual((self.payload,self.manifest),
                    stage(restored,'fixture','r1',[('c',1)],artifacts={'a':SOURCE}))
            finally:
                restored.close()

    def test_staging_preserves_caller_transaction(self):
        self.db.execute("UPDATE evidence SET rights='restricted'")
        with self.assertRaises(ValueError): self.export()
        self.assertTrue(self.db.in_transaction)
        self.db.rollback()
        self.assertEqual((self.payload,self.manifest), self.export())
        self.assertFalse(self.db.in_transaction)

    def test_noncanonical_or_invalid_json(self):
        for raw in (b'[]',b'null',b'{',self.payload+b' ',b'{"fixture":true,"fixture":true}'):
            self.assertFalse(verify(raw,self.manifest))

    def test_order_independent_selection(self):
        self.db.executescript("""
        INSERT INTO claim VALUES ('fixture','b',1,'s','another','observed',NULL,'fixture only',NULL,NULL);
        INSERT INTO claim_evidence VALUES ('fixture','b',1,'e');
        INSERT INTO review VALUES ('fixture','b',1,'r','approved','fixture reviewer','fixture-date');
        """)
        approve(self.db,'b')
        a = stage(self.db,'fixture','r1',[('c',1),('b',1)],artifacts={'a':SOURCE})
        b = stage(self.db,'fixture','r1',[('b',1),('c',1)],artifacts={'a':SOURCE})
        self.assertEqual(a,b)

    def test_reference_conflicts(self):
        def conflict(p,m):
            original=p['claims'][0]
            second=json.loads(json.dumps(original))
            second['id']='d'
            second['evidence'][0]['sha256']='b'*64
            p['claims'].append(second)
            m['claim_count']=2
        self.assert_invalid_mutation(conflict)

    def test_dangling_cross_edition_reference(self):
        self.db.commit()
        self.db.execute('PRAGMA foreign_keys=OFF')
        self.db.execute("INSERT INTO edition VALUES ('other','synthetic')")
        self.db.execute("INSERT INTO claim_evidence VALUES ('other','c',1,'e')")
        self.db.commit()
        self.db.execute('PRAGMA foreign_keys=ON')
        with self.assertRaisesRegex(ValueError,'invalid database references'):
            self.export()

    def test_unapproved_nested_field_cannot_be_smuggled_by_manifest(self):
        self.assert_invalid_mutation(lambda p,m: m.update(private_path='/private/archive'))
