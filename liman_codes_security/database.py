import os
import sqlite3
from contextlib import contextmanager

DB_PATH = os.getenv("LIMAN_SECURITY_DB", "liman_codes_security.sqlite3")

@contextmanager
def connect():
    conn = sqlite3.connect(DB_PATH, timeout=15)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()

def initialize():
    with connect() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS redeem_codes (
                code_hash TEXT PRIMARY KEY,
                plan TEXT NOT NULL CHECK(plan IN ('PLUS', 'PRO')),
                created_at INTEGER NOT NULL,
                expires_at INTEGER NOT NULL,
                payment_reference TEXT NOT NULL UNIQUE,
                redeemed_at INTEGER,
                redeemed_by TEXT
            )
        """)
        db.execute("""
            CREATE TABLE IF NOT EXISTS entitlements (
                user_id TEXT PRIMARY KEY,
                plan TEXT NOT NULL CHECK(plan IN ('PLUS', 'PRO')),
                activated_at INTEGER NOT NULL,
                expires_at INTEGER
            )
        """)
