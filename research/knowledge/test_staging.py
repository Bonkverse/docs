import unittest
from knowledge import connect
from staging import stage, verify, digest
from workflow import prepare_review, record_review

SOURCE = b"fixture line one\nfixture line two\n"

def approve(db, cid='c', revision=1, rid='bound', decision='approved'):
    args={'a':SOURCE}
    snapshot=prepare_review(db,'fixture',cid,revision,artifacts=args)
    record_review(db,'fixture',cid,revision,rid,decision,'PRIVATE_REVIEWER','fixture-date',
                  expected_sha256=digest(snapshot),artifacts=args)

class StagingTests(unittest.TestCase):
    def setUp(self):
        self.db=connect(':memory:')
        self.addCleanup(self.db.close)
        self.db.executescript("""
        INSERT INTO edition VALUES ('fixture','synthetic');
        INSERT INTO symbol VALUES ('fixture','s','native_fixture');
        INSERT INTO claim VALUES ('fixture','c',1,'s','synthetic','observed',NULL,'fixture only',NULL,NULL);
        INSERT INTO artifact VALUES ('fixture','a','native','aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa');
        INSERT INTO evidence VALUES ('fixture','e','a',1,2,'approved_metadata');
        INSERT INTO claim_evidence VALUES ('fixture','c',1,'e');
        INSERT INTO review VALUES ('fixture','c',1,'r','approved','PRIVATE_REVIEWER','fixture-date');
        """)
        self.db.execute("UPDATE artifact SET sha256=?", (digest(SOURCE),))
        approve(self.db)
        self.db.commit()
    def export(self):
        return stage(self.db,'fixture','r1',[('c',1)], artifacts={'a': SOURCE})
    def test_deterministic_and_private_fields(self):
        first=self.export()
        self.assertEqual(first,self.export())
        self.assertTrue(verify(*first))
        self.assertNotIn(b'PRIVATE_REVIEWER',first[0]+first[1])
        self.assertFalse(verify(first[0]+b' ',first[1]))
    def test_unapproved(self):
        self.db.execute("INSERT INTO claim VALUES ('fixture','new',1,'s','unapproved','observed',NULL,'fixture only',NULL,NULL)")
        self.db.execute("INSERT INTO claim_evidence VALUES ('fixture','new',1,'e')")
        self.db.execute("INSERT INTO review VALUES ('fixture','new',1,'legacy','approved','reviewer','date')")
        with self.assertRaises(ValueError): stage(self.db,'fixture','r1',[('new',1)],artifacts={'a':SOURCE})
    def test_restricted(self):
        self.db.execute("UPDATE evidence SET rights='restricted'")
        with self.assertRaises(ValueError): self.export()
    def test_missing_evidence(self):
        self.db.execute('DELETE FROM claim_evidence')
        with self.assertRaises(ValueError): self.export()
    def test_superseded(self):
        self.db.execute("INSERT INTO claim VALUES ('fixture','c',2,'s','new','observed',NULL,'fixture only',NULL,1)")
        with self.assertRaises(ValueError): self.export()
    def test_wrong_edition(self):
        with self.assertRaises(ValueError): stage(self.db,'wrong','r1',[('c',1)], artifacts={'a': SOURCE})
    def test_duplicate(self):
        with self.assertRaises(ValueError): stage(self.db,'fixture','r1',[('c',1),('c',1)], artifacts={'a': SOURCE})
    def test_real_edition_blocked(self):
        self.db.execute("UPDATE edition SET client_version='v49'")
        with self.assertRaises(ValueError): self.export()
    def test_unknown_and_derived(self):
        for kind in ('unknown','derived','validation'):
            self.db.execute("INSERT INTO claim VALUES ('fixture',?,1,'s','candidate',?,NULL,'fixture only','premise',NULL)",(kind,kind))
            with self.assertRaises(ValueError): stage(self.db,'fixture','r1',[(kind,1)], artifacts={'a': SOURCE})
    def test_disputed(self):
        self.db.execute("INSERT INTO review VALUES ('fixture','c',1,'r2','rejected','other','fixture-date')")
        with self.assertRaises(ValueError): self.export()

