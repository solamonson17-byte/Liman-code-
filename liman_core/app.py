"""Initial API nucleus for LIMAN-1.

This service is designed to sit between Liman Code clients and a self-hosted
model endpoint. Client apps do not store or receive model-provider API keys.
"""
from __future__ import annotations

import json
import os
import time
import urllib.error
import urllib.request
from collections import defaultdict, deque
from threading import Lock
from typing import Literal

from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, field_validator

from model_gateway import (
    ModelGatewayError,
    ModelNotConfigured,
    generate_chat_completion,
)

APPWRITE_ENDPOINT = os.getenv(
    "APPWRITE_ENDPOINT", "https://cloud.appwrite.io/v1"
).rstrip("/")
APPWRITE_PROJECT_ID = os.getenv("APPWRITE_PROJECT_ID", "").strip()

VERSION_PROFILES = {
    "2.6": {
        "name": "Liman Code 2.6",
        "tier": "mini",
        "description": "Perfil leve para conversas e tarefas cotidianas.",
    },
    "3.2": {
        "name": "Liman Code 3.2",
        "tier": "standard",
        "description": "Perfil com maior esforço de raciocínio.",
    },
    "6.3": {
        "name": "Liman Code 6.3",
        "tier": "advanced",
        "description": "Perfil avançado; recursos multimídia serão conectados em etapas futuras.",
    },
    "142.45": {
        "name": "Liman Code 142.45",
        "tier": "plus",
        "description": "Perfil premium planejado; ferramentas avançadas ainda não estão ativas.",
    },
}

SYSTEM_INSTRUCTION = (
    "Você é o LIMAN-1, assistente do Liman Code. Responda em português "
    "quando o usuário escrever em português. Seja claro, útil e honesto. "
    "Não invente pesquisas, fontes, arquivos, imagens, vídeos ou ações. "
    "Nesta versão inicial, pesquisa na internet, biblioteca RAG, geração de "
    "imagens/vídeos e controle do computador ainda não estão conectados. "
    "Se perguntarem por esses recursos, explique essa limitação sem fingir "
    "que executou a tarefa."
)

app = FastAPI(
    title="LIMAN-1 Core API",
    version="0.1.0",
    description="Núcleo central inicial do Liman-1 para clientes Windows e Android.",
)

allowed_origins = [
    value.strip()
    for value in os.getenv("LIMAN_ALLOWED_ORIGINS", "").split(",")
    if value.strip()
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type", "X-Appwrite-User-JWT"],
)

_rate_lock = Lock()
_rate_windows: dict[str, deque[float]] = defaultdict(deque)
RATE_LIMIT = 30
RATE_WINDOW_SECONDS = 60


class ChatMessage(BaseModel):
    role: Literal["user", "assistant"]
    content: str = Field(min_length=1, max_length=12000)

    @field_validator("content")
    @classmethod
    def content_must_not_be_blank(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("A mensagem não pode estar vazia.")
        return value.strip()


class ChatRequest(BaseModel):
    version: Literal["2.6", "3.2", "6.3", "142.45"] = "2.6"
    message: str = Field(min_length=1, max_length=12000)
    history: list[ChatMessage] = Field(default_factory=list, max_length=20)

    @field_validator("message")
    @classmethod
    def message_must_not_be_blank(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("A mensagem não pode estar vazia.")
        return value.strip()


def authenticate_appwrite_user(jwt: str) -> str:
    """Validate the current Appwrite session; never trust a client user ID."""
    if not jwt or not APPWRITE_PROJECT_ID:
        raise HTTPException(
            status_code=401,
            detail="Entre na sua conta do Liman Code para continuar.",
        )
    request = urllib.request.Request(
        APPWRITE_ENDPOINT + "/account",
        headers={
            "X-Appwrite-Project": APPWRITE_PROJECT_ID,
            "X-Appwrite-JWT": jwt,
            "Accept": "application/json",
        },
        method="GET",
    )
    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            account = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        raise HTTPException(
            status_code=401, detail="Sua sessão é inválida ou expirou."
        ) from exc
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        raise HTTPException(
            status_code=503, detail="Não foi possível validar sua sessão agora."
        ) from exc

    user_id = account.get("$id") if isinstance(account, dict) else None
    if not user_id:
        raise HTTPException(status_code=401, detail="Sessão inválida.")
    return str(user_id)


def enforce_rate_limit(user_id: str) -> None:
    now = time.monotonic()
    with _rate_lock:
        attempts = _rate_windows[user_id]
        while attempts and now - attempts[0] >= RATE_WINDOW_SECONDS:
            attempts.popleft()
        if len(attempts) >= RATE_LIMIT:
            raise HTTPException(
                status_code=429,
                detail="Limite temporário de mensagens atingido. Aguarde um minuto.",
            )
        attempts.append(now)


def build_messages(body: ChatRequest) -> list[dict[str, str]]:
    messages = [{"role": "system", "content": SYSTEM_INSTRUCTION}]
    messages.extend(
        {"role": item.role, "content": item.content} for item in body.history
    )
    messages.append({"role": "user", "content": body.message})
    return messages


@app.get("/health")
def health() -> dict:
    configured = bool(
        os.getenv("LIMAN_MODEL_BASE_URL", "").strip()
        and (
            os.getenv("LIMAN_MODEL_NAME", "").strip()
            or any(os.getenv(name, "").strip() for name in VERSION_PROFILES_MODEL_ENVS())
        )
    )
    return {
        "service": "LIMAN-1 Core",
        "status": "online",
        "model_configured": configured,
        "stage": "core-api",
    }


def VERSION_PROFILES_MODEL_ENVS() -> tuple[str, ...]:
    return ("LIMAN_MODEL_26", "LIMAN_MODEL_32", "LIMAN_MODEL_63", "LIMAN_MODEL_142")


@app.get("/v1/models")
def list_models() -> dict:
    """List planned profiles without claiming that their model weights are live."""
    return {
        "data": [
            {
                "id": version,
                **profile,
                "inference_ready": bool(
                    os.getenv("LIMAN_MODEL_BASE_URL", "").strip()
                    and (
                        os.getenv("LIMAN_MODEL_NAME", "").strip()
                        or os.getenv(VERSION_PROFILES_MODEL_ENVS()[index], "").strip()
                    )
                ),
            }
            for index, (version, profile) in enumerate(VERSION_PROFILES.items())
        ]
    }


@app.post("/v1/chat")
def chat(
    body: ChatRequest,
    x_appwrite_user_jwt: str = Header(default="", alias="X-Appwrite-User-JWT"),
) -> dict:
    user_id = authenticate_appwrite_user(x_appwrite_user_jwt)
    enforce_rate_limit(user_id)
    try:
        answer = generate_chat_completion(body.version, build_messages(body))
    except ModelNotConfigured as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except ModelGatewayError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc

    return {
        "id": "liman-core-response",
        "model": body.version,
        "answer": answer,
        "usage": {"tracked": False},
    }
