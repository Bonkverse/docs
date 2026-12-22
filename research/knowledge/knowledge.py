"""Local-only SQLite experiment; no publication or network access."""
import sqlite3
from pathlib import Path

SCHEMA_VERSION = 2

def connect(path):
    db = sqlite3.connect(path)
    try:
        db.execute('PRAGMA foreign_keys=ON')
        db.execute('PRAGMA recursive_triggers=ON')
        version = db.execute('PRAGMA user_version').fetchone()[0]
        if version == 0:
            if db.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchone():
                raise ValueError('Refusing unversioned nonempty database')
            db.executescript('BEGIN;\n' + Path(__file__).with_name('schema.sql').read_text() + '\nCOMMIT;')
            version = 1
        if version == 1:
            db.executescript('BEGIN;\n' + Path(__file__).with_name('migration_002.sql').read_text() + '\nCOMMIT;')
            version = 2
        if version != SCHEMA_VERSION:
            raise ValueError(f'Unsupported schema version: {version}')
        return db
    except BaseException:
        db.close()
        raise

