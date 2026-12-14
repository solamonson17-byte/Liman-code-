import os
import time

from database import connect
from code_generator import hash_code

def redeem(code: str, user_id: str):
    if not user_id or len(user_id) > 200:
        return {"ok": False, "error": "Identificação de usuário inválida."}

    duration = os.getenv("LIMAN_PLAN_DURATION_DAYS")
    if not duration:
        return {"ok": False, "error": "Duração dos planos ainda não configurada pelo administrador."}
    try:
        duration_days = int(duration)
        if duration_days < 1:
            raise ValueError
    except ValueError:
        return {"ok": False, "error": "Configuração de duração inválida."}

    now = int(time.time())
    digest = hash_code(code)

    with connect() as db:
        db.execute("BEGIN IMMEDIATE")
        row = db.execute(
            "SELECT * FROM redeem_codes WHERE code_hash = ?", (digest,)
        ).fetchone()

        if row is None:
            return {"ok": False, "error": "Código inválido."}
        if row["redeemed_at"] is not None:
            return {"ok": False, "error": "Este código já foi utilizado."}
        if now > row["expires_at"]:
            return {"ok": False, "error": "Este código expirou."}

        expires_at = now + duration_days * 86400
        db.execute(
            """UPDATE redeem_codes SET redeemed_at = ?, redeemed_by = ?
               WHERE code_hash = ? AND redeemed_at IS NULL""",
            (now, user_id, digest)
        )
        if db.total_changes < 1:
            return {"ok": False, "error": "Não foi possível resgatar o código."}

        db.execute(
            """INSERT INTO entitlements(user_id, plan, activated_at, expires_at)
               VALUES (?, ?, ?, ?)
               ON CONFLICT(user_id) DO UPDATE SET
                 plan = excluded.plan,
                 activated_at = excluded.activated_at,
                 expires_at = excluded.expires_at""",
            (user_id, row["plan"], now, expires_at)
        )

    return {"ok": True, "plan": row["plan"], "expires_at": expires_at}
