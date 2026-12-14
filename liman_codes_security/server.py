import os
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel, Field

from database import initialize
from code_generator import issue_paid_code
from code_validator import redeem

app = FastAPI(title="Liman Codes Security", version="0.1.0")

@app.on_event("startup")
def startup():
    initialize()

class RedeemRequest(BaseModel):
    code: str = Field(min_length=20, max_length=30)
    user_id: str = Field(min_length=1, max_length=200)

class IssueRequest(BaseModel):
    plan: str
    payment_reference: str

@app.get("/health")
def health():
    return {"service": "Liman Codes Security", "status": "online"}

@app.post("/redeem")
def redeem_code(body: RedeemRequest):
    result = redeem(body.code, body.user_id)
    if not result["ok"]:
        raise HTTPException(status_code=400, detail=result["error"])
    return result

@app.post("/admin/issue-paid-code")
def issue_code(body: IssueRequest, x_admin_key: str = Header(default="")):
    expected = os.getenv("LIMAN_ADMIN_KEY")
    if not expected or x_admin_key != expected:
        raise HTTPException(status_code=403, detail="Acesso administrativo negado.")
    try:
        code = issue_paid_code(body.plan, body.payment_reference)
    except (ValueError, RuntimeError) as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    return {"code": code, "plan": body.plan.upper(), "valid_for_seconds": 1200}

