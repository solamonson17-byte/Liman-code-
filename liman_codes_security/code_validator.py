import os
import time

from database import connect
from code_generator import hash_code

ACCESS_DAYS = int(os.getenv("LIMAN_ACCESS_DURATION_DAYS", "30"))

def redeem(code: str, authenticated_user_id: str):
    if not authenticated_user_id or len(authenticated_user_id) > 200:
        return {"ok": False, "error": "Sessão inválida."}
    if ACCESS_DAYS != 30:
        return {"ok": False, "error": "A duração configurada não corresponde aos 30 dias definidos."}
    try:
        digest = hash_code(code)
    except (ValueError, RuntimeError):
        return {"ok": False, "error": "Código inválido."}

    now = int(time.time())
    with connect() as db:
        db.execute("BEGIN IMMEDIATE")
        row = db.execute("SELECT * FROM redeem_codes WHERE code_hash = ?", (digest,)).fetchone()
        if row is None:
            return {"ok": False, "error": "Código inválido."}
        if row["revoked_at"] is not None:
            return {"ok": False, "error": "Este código foi revogado."}
        if row["redeemed_at"] is not None:
            return {"ok": False, "error": "Este código já foi utilizado."}
        if now >= row["expires_at"]:
            return {"ok": False, "error": "Este código expirou. Peça um novo código ao suporte."}

        access_expires = now + 30 * 86400
        updated = db.execute("""UPDATE redeem_codes SET redeemed_at = ?, redeemed_by = ?
            WHERE code_hash = ? AND redeemed_at IS NULL AND revoked_at IS NULL""",
            (now, authenticated_user_id, digest))
        if updated.rowcount != 1:
            return {"ok": False, "error": "Este código já foi utilizado ou não está disponível."}

        db.execute("""INSERT INTO entitlements(user_id, plan, activated_at, expires_at)
            VALUES (?, ?, ?, ?) ON CONFLICT(user_id) DO UPDATE SET
            plan=excluded.plan, activated_at=excluded.activated_at, expires_at=excluded.expires_at""",
            (authenticated_user_id, row["plan"], now, access_expires))
        db.execute("""INSERT INTO security_audit(actor_id, action, target, created_at)
            VALUES (?, ?, ?, ?)""", (authenticated_user_id, "code.redeemed", row["plan"], now))
    return {"ok": True, "plan": row["plan"], "activated_at": now, "expires_at": access_expires}
