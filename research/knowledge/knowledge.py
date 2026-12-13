"""Local-only SQLite experiment; no publication or network access."""
import sqlite3
from pathlib import Path

SCHEMA_VERSION = 1

def connect(path):
    db = sqlite3.connect(path)
    try:
        db.execute('PRAGMA foreign_keys=ON')
        version = db.execute('PRAGMA user_version').fetchone()[0]
        if version == 0:
            if db.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchone():
                raise ValueError('Refusing unversioned nonempty database')
            db.executescript('BEGIN;\n' + Path(__file__).with_name('schema.sql').read_text() + '\nCOMMIT;')
        elif version != SCHEMA_VERSION:
            raise ValueError(f'Unsupported schema version: {version}')
        return db
    except BaseException:
        db.close()
        raise
