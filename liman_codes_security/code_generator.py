import hashlib
import hmac
import os
import secrets
import string
import time
import uuid

from database import connect

ALPHABET = string.ascii_uppercase + string.digits
CODE_LENGTH = 10
CODE_TTL_SECONDS = 20 * 60

def _pepper():
    value = os.getenv("LIMAN_CODE_PEPPER")
    if not value or len(value) < 32:
        raise RuntimeError("Configure LIMAN_CODE_PEPPER com pelo menos 32 caracteres aleatórios.")
    return value.encode("utf-8")

def normalize_code(code: str) -> str:
    return "".join(ch for ch in str(code).upper() if ch in ALPHABET)

def hash_code(code: str) -> str:
    normalized = normalize_code(code)
    if len(normalized) != CODE_LENGTH:
        raise ValueError("O código deve ter exatamente 10 caracteres alfanuméricos.")
    return hmac.new(_pepper(), normalized.encode("ascii"), hashlib.sha256).hexdigest()

def generate_code() -> str:
    raw = "".join(secrets.choice(ALPHABET) for _ in range(CODE_LENGTH))
    return raw[:5] + "-" + raw[5:]

def issue_code(plan: str, issued_by: str, payment_reference: str | None = None) -> str:
    plan = str(plan).upper()
    if plan not in {"PLUS", "PRO"}:
        raise ValueError("Plano inválido.")
    if not issued_by or len(issued_by) > 200:
        raise ValueError("Administrador inválido.")
    now = int(time.time())
    reference = payment_reference or ("ADMIN:" + str(uuid.uuid4()))
    if len(reference) > 200:
        raise ValueError("Referência inválida.")
    for _ in range(5):
        code = generate_code()
        try:
            with connect() as db:
                db.execute("BEGIN IMMEDIATE")
                db.execute("""INSERT INTO redeem_codes
                    (code_hash, plan, created_at, expires_at, payment_reference, issued_by)
                    VALUES (?, ?, ?, ?, ?, ?)""",
                    (hash_code(code), plan, now, now + CODE_TTL_SECONDS, reference, issued_by))
                db.execute("""INSERT INTO security_audit(actor_id, action, target, created_at)
                    VALUES (?, ?, ?, ?)""", (issued_by, "code.created", plan, now))
            return code
        except Exception as exc:
            if "UNIQUE constraint failed" not in str(exc):
                raise
    raise RuntimeError("Não foi possível gerar um código exclusivo. Tente novamente.")

def issue_paid_code(plan: str, payment_reference: str) -> str:
    return issue_code(plan, "payment-webhook", payment_reference)
