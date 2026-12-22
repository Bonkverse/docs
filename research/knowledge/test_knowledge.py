import sqlite3
import tempfile
import unittest
from pathlib import Path
from knowledge import connect

class FoundationTests(unittest.TestCase):
    def setUp(self):
        self.db = connect(':memory:')
        self.addCleanup(self.db.close)
        self.db.execute("INSERT INTO edition VALUES ('fixture','synthetic')")
        self.db.execute("INSERT INTO symbol VALUES ('fixture','s','native_fixture')")
        self.db.execute("INSERT INTO claim VALUES ('fixture','c',1,'s','synthetic','observed',NULL,'fixture only',NULL,NULL)")

    def test_cross_edition(self):
        self.db.execute("INSERT INTO edition VALUES ('other','synthetic')")
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO relationship VALUES ('other','s','s','related')")

    def test_invalid_artifact(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO artifact VALUES ('fixture','a','native','bad')")

    def test_missing_evidence_artifact(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO evidence VALUES ('fixture','e','missing',1,2,'restricted')")

    def test_immutable_revision(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("UPDATE claim SET statement='changed'")
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute('DELETE FROM claim')
        self.db.execute("INSERT INTO claim VALUES ('fixture','c',2,'s','correction','observed',NULL,'fixture only',NULL,1)")
        self.assertEqual(self.db.execute('SELECT count(*) FROM claim').fetchone()[0],2)

    def test_derived_requires_derivation(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO claim VALUES ('fixture','d',1,'s','derived','derived',NULL,'fixture only',NULL,NULL)")

    def test_reopen_and_backup(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)/'backup.sqlite'
            self.db.commit()
            with sqlite3.connect(path) as target:
                self.db.backup(target)
            target.close()
            restored = connect(path)
            try:
                self.assertEqual(list(self.db.iterdump()),list(restored.iterdump()))
                self.assertEqual(restored.execute('PRAGMA user_version').fetchone()[0],2)
            finally:
                restored.close()

    def test_unknown_schema(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)/'future.sqlite'
            db = sqlite3.connect(path)
            db.execute('PRAGMA user_version=99')
            db.close()
            with self.assertRaises(ValueError):
                connect(path)

if __name__ == '__main__':
    unittest.main()

