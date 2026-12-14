import hashlib
import hmac
import os
import secrets
import string
import time

from database import connect

ALPHABET = string.ascii_uppercase + string.digits
CODE_LENGTH = 20
CODE_TTL_SECONDS = 20 * 60

def _pepper():
    value = os.getenv("LIMAN_CODE_PEPPER")
    if not value:
        raise RuntimeError("Configure LIMAN_CODE_PEPPER antes de iniciar.")
    return value.encode("utf-8")

def hash_code(code: str) -> str:
    normalized = code.replace("-", "").strip().upper()
    return hmac.new(_pepper(), normalized.encode("utf-8"), hashlib.sha256).hexdigest()

def generate_code() -> str:
    raw = "".join(secrets.choice(ALPHABET) for _ in range(CODE_LENGTH))
    return "-".join(raw[i:i+4] for i in range(0, CODE_LENGTH, 4))

def issue_paid_code(plan: str, payment_reference: str) -> str:
    """Chame somente depois de confirmar o pagamento no provedor."""
    plan = plan.upper()
    if plan not in {"PLUS", "PRO"}:
        raise ValueError("Plano inválido.")
    if not payment_reference or len(payment_reference) > 200:
        raise ValueError("Referência de pagamento inválida.")

    code = generate_code()
    now = int(time.time())
    with connect() as db:
        db.execute(
            """INSERT INTO redeem_codes
               (code_hash, plan, created_at, expires_at, payment_reference)
               VALUES (?, ?, ?, ?, ?)""",
            (hash_code(code), plan, now, now + CODE_TTL_SECONDS, payment_reference)
        )
    return code
