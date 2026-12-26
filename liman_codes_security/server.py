import hashlib
import hmac
import json
import os
import time
import urllib.error
import urllib.request

from fastapi import FastAPI, Header, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from database import connect, initialize
from code_generator import issue_code, _pepper
from code_validator import redeem

APPWRITE_ENDPOINT = os.getenv("APPWRITE_ENDPOINT", "https://cloud.appwrite.io/v1").rstrip("/")
APPWRITE_PROJECT_ID = os.getenv("APPWRITE_PROJECT_ID", "")
OWNER_USER_ID = os.getenv("OWNER_USER_ID", "")
RATE_LIMIT = 8
RATE_WINDOW = 600

app = FastAPI(title="Liman Code Security API", version="1.0.0")
allowed_origins = [item.strip() for item in os.getenv("LIMAN_ALLOWED_ORIGINS", "").split(",") if item.strip()]
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type", "X-Appwrite-User-JWT"],
)

@app.on_event("startup")
def startup():
    initialize()

class RedeemRequest(BaseModel):
    code: str = Field(min_length=10, max_length=12, pattern=r"^[A-Za-z0-9-]+$")

class IssueRequest(BaseModel):
    plan: str = Field(pattern=r"^(PLUS|PRO|plus|pro)$")

def authenticated_user(jwt: str):
    if not jwt or not APPWRITE_PROJECT_ID:
        raise HTTPException(status_code=401, detail="Entre na sua conta para continuar.")
    req = urllib.request.Request(APPWRITE_ENDPOINT + "/account",
        headers={"X-Appwrite-Project": APPWRITE_PROJECT_ID, "X-Appwrite-JWT": jwt, "Accept": "application/json"},
        method="GET")
    try:
        with urllib.request.urlopen(req, timeout=10) as response:
            user = json.loads(response.read().decode("utf-8"))
        user_id = user.get("$id")
        if not user_id:
            raise HTTPException(status_code=401, detail="Sessão inválida.")
        return user_id
    except urllib.error.HTTPError:
        raise HTTPException(status_code=401, detail="Sessão inválida ou expirada.")
    except urllib.error.URLError:
        raise HTTPException(status_code=503, detail="Não foi possível validar a sessão no Appwrite.")

def require_owner(user_id: str):
    if not OWNER_USER_ID or not hmac.compare_digest(user_id, OWNER_USER_ID):
        raise HTTPException(status_code=403, detail="Acesso exclusivo do proprietário.")

def rate_limit(bucket: str):
    now = int(time.time())
    with connect() as db:
        db.execute("BEGIN IMMEDIATE")
        row = db.execute("SELECT window_started, attempts FROM security_attempts WHERE bucket=?", (bucket,)).fetchone()
        if row is None or now - row["window_started"] >= RATE_WINDOW:
            db.execute("""INSERT INTO security_attempts(bucket, window_started, attempts) VALUES (?, ?, 1)
                ON CONFLICT(bucket) DO UPDATE SET window_started=excluded.window_started, attempts=1""", (bucket, now))
            return
        if row["attempts"] >= RATE_LIMIT:
            raise HTTPException(status_code=429, detail="Muitas tentativas. Aguarde 10 minutos.")
        db.execute("UPDATE security_attempts SET attempts=attempts+1 WHERE bucket=?", (bucket,))

@app.get("/health")
def health():
    return {"service": "Liman Code Security API", "status": "online"}

@app.get("/api/me")
def me(x_appwrite_user_jwt: str = Header(default="")):
    user_id = authenticated_user(x_appwrite_user_jwt)
    with connect() as db:
        row = db.execute("SELECT plan, activated_at, expires_at FROM entitlements WHERE user_id=?", (user_id,)).fetchone()
    active = bool(row and row["expires_at"] > int(time.time()))
    return {"user_id": user_id, "is_owner": bool(OWNER_USER_ID and hmac.compare_digest(user_id, OWNER_USER_ID)),
            "entitlement": dict(row) if active else None}

@app.post("/api/redeem")
def redeem_code(body: RedeemRequest, request: Request, x_appwrite_user_jwt: str = Header(default="")):
    user_id = authenticated_user(x_appwrite_user_jwt)
    remote = request.client.host if request.client else "unknown"
    bucket = hmac.new(_pepper(), remote.encode(), hashlib.sha256).hexdigest()
    rate_limit(bucket)
    result = redeem(body.code, user_id)
    if not result["ok"]:
        raise HTTPException(status_code=400, detail=result["error"])
    return result

@app.post("/api/admin/codes")
def create_code(body: IssueRequest, x_appwrite_user_jwt: str = Header(default="")):
    user_id = authenticated_user(x_appwrite_user_jwt)
    require_owner(user_id)
    try:
        code = issue_code(body.plan, user_id)
    except (ValueError, RuntimeError) as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    return {"code": code, "plan": body.plan.upper(), "redeem_expires_in_seconds": 1200,
            "access_duration_days_after_redeem": 30}

@app.get("/api/admin/codes")
def list_codes(x_appwrite_user_jwt: str = Header(default="")):
    user_id = authenticated_user(x_appwrite_user_jwt)
    require_owner(user_id)
    with connect() as db:
        rows = db.execute("""SELECT code_hash, plan, created_at, expires_at, redeemed_at,
            redeemed_by, revoked_at, issued_by FROM redeem_codes ORDER BY created_at DESC LIMIT 200""").fetchall()
    now = int(time.time())
    result = []
    for row in rows:
        item = dict(row)
        item["status"] = "revoked" if item["revoked_at"] else "used" if item["redeemed_at"] else "expired" if now >= item["expires_at"] else "available"
        result.append(item)
    return {"codes": result}

@app.post("/api/admin/codes/{code_hash}/revoke")
def revoke_code(code_hash: str, x_appwrite_user_jwt: str = Header(default="")):
    user_id = authenticated_user(x_appwrite_user_jwt)
    require_owner(user_id)
    if len(code_hash) != 64 or any(c not in "0123456789abcdef" for c in code_hash.lower()):
        raise HTTPException(status_code=400, detail="Identificador inválido.")
    now = int(time.time())
    with connect() as db:
        db.execute("BEGIN IMMEDIATE")
        updated = db.execute("""UPDATE redeem_codes SET revoked_at=?
            WHERE code_hash=? AND redeemed_at IS NULL AND revoked_at IS NULL""", (now, code_hash.lower()))
        if updated.rowcount != 1:
            raise HTTPException(status_code=409, detail="Código não encontrado, já usado ou já revogado.")
        db.execute("""INSERT INTO security_audit(actor_id, action, target, created_at)
            VALUES (?, ?, ?, ?)""", (user_id, "code.revoked", code_hash[:12], now))
    return {"ok": True}

@app.get("/api/admin/entitlements")
def list_entitlements(x_appwrite_user_jwt: str = Header(default="")):
    user_id = authenticated_user(x_appwrite_user_jwt)
    require_owner(user_id)
    with connect() as db:
        rows = db.execute("SELECT user_id, plan, activated_at, expires_at FROM entitlements ORDER BY activated_at DESC LIMIT 500").fetchall()
    return {"users": [dict(row) for row in rows]}

@app.get("/api/admin/audit")
def list_audit(x_appwrite_user_jwt: str = Header(default="")):
    user_id = authenticated_user(x_appwrite_user_jwt)
    require_owner(user_id)
    with connect() as db:
        rows = db.execute("SELECT actor_id, action, target, created_at FROM security_audit ORDER BY id DESC LIMIT 200").fetchall()
    return {"events": [dict(row) for row in rows]}
