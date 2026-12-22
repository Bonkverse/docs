"""Small local SQLite concurrency experiment, not a PostgreSQL benchmark."""
import sqlite3
import tempfile
import unittest
from pathlib import Path
from knowledge import connect

class EngineTests(unittest.TestCase):
    def test_wal_reader_and_single_writer(self):
        with tempfile.TemporaryDirectory() as directory:
            path=Path(directory)/'evaluation.sqlite'
            writer=connect(path)
            reader=connect(path)
            try:
                self.assertEqual(writer.execute('PRAGMA journal_mode=WAL').fetchone()[0],'wal')
                reader.execute('PRAGMA busy_timeout=0')
                writer.execute('BEGIN IMMEDIATE')
                writer.execute("INSERT INTO edition VALUES ('fixture','synthetic')")
                self.assertEqual(reader.execute('SELECT count(*) FROM edition').fetchone()[0],0)
                with self.assertRaisesRegex(sqlite3.OperationalError,'locked'):
                    reader.execute('BEGIN IMMEDIATE')
                writer.commit()
                self.assertEqual(reader.execute('SELECT count(*) FROM edition').fetchone()[0],1)
            finally:
                writer.close()
                reader.close()
