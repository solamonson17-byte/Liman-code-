import os
import sqlite3
from contextlib import contextmanager

DB_PATH = os.getenv("LIMAN_SECURITY_DB", "liman_codes_security.sqlite3")

@contextmanager
def connect():
    conn = sqlite3.connect(DB_PATH, timeout=20, isolation_level=None)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute("PRAGMA busy_timeout = 20000")
    try:
        yield conn
        if conn.in_transaction:
            conn.commit()
    except Exception:
        if conn.in_transaction:
            conn.rollback()
        raise
    finally:
        conn.close()

def initialize():
    with connect() as db:
        db.execute("""CREATE TABLE IF NOT EXISTS redeem_codes (
            code_hash TEXT PRIMARY KEY,
            plan TEXT NOT NULL CHECK(plan IN ('PLUS', 'PRO')),
            created_at INTEGER NOT NULL,
            expires_at INTEGER NOT NULL,
            payment_reference TEXT NOT NULL UNIQUE,
            redeemed_at INTEGER,
            redeemed_by TEXT,
            revoked_at INTEGER,
            issued_by TEXT
        )""")
        columns = {row["name"] for row in db.execute("PRAGMA table_info(redeem_codes)")}
        if "revoked_at" not in columns:
            db.execute("ALTER TABLE redeem_codes ADD COLUMN revoked_at INTEGER")
        if "issued_by" not in columns:
            db.execute("ALTER TABLE redeem_codes ADD COLUMN issued_by TEXT")
        db.execute("""CREATE TABLE IF NOT EXISTS entitlements (
            user_id TEXT PRIMARY KEY,
            plan TEXT NOT NULL CHECK(plan IN ('PLUS', 'PRO')),
            activated_at INTEGER NOT NULL,
            expires_at INTEGER NOT NULL
        )""")
        db.execute("""CREATE TABLE IF NOT EXISTS security_attempts (
            bucket TEXT PRIMARY KEY, window_started INTEGER NOT NULL, attempts INTEGER NOT NULL
        )""")
        db.execute("""CREATE TABLE IF NOT EXISTS security_audit (
            id INTEGER PRIMARY KEY AUTOINCREMENT, actor_id TEXT NOT NULL,
            action TEXT NOT NULL, target TEXT, created_at INTEGER NOT NULL
        )""")
