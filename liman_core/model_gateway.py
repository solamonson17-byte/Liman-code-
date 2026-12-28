"""Server-side gateway for the LIMAN-1 model.

The mobile/desktop clients never receive model-provider credentials. The
gateway connects only to a model endpoint configured in the server environment.
"""
from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from typing import Mapping, Sequence


VERSION_ENV = {
    "2.6": "LIMAN_MODEL_26",
    "3.2": "LIMAN_MODEL_32",
    "6.3": "LIMAN_MODEL_63",
    "142.45": "LIMAN_MODEL_142",
}


class ModelNotConfigured(RuntimeError):
    """Raised when no self-hosted model endpoint has been configured."""


class ModelGatewayError(RuntimeError):
    """Raised when the configured model endpoint cannot complete a request."""


def get_model_settings(
    version: str, environ: Mapping[str, str] | None = None
) -> tuple[str, str, str]:
    """Return (base_url, model_name, server_token) for a supported version."""
    env = os.environ if environ is None else environ
    if version not in VERSION_ENV:
        raise ValueError("Versão do LIMAN-1 não reconhecida.")

    base_url = env.get("LIMAN_MODEL_BASE_URL", "").strip().rstrip("/")
    version_model = env.get(VERSION_ENV[version], "").strip()
    default_model = env.get("LIMAN_MODEL_NAME", "").strip()
    model_name = version_model or default_model
    server_token = env.get("LIMAN_MODEL_TOKEN", "").strip()

    if not base_url or not model_name:
        raise ModelNotConfigured(
            "O modelo-base ainda não foi conectado ao servidor LIMAN-1."
        )
    return base_url, model_name, server_token


def generate_chat_completion(
    version: str,
    messages: Sequence[dict[str, str]],
    *,
    environ: Mapping[str, str] | None = None,
    timeout: int = 90,
) -> str:
    """Call a self-hosted OpenAI-compatible model endpoint from the server."""
    base_url, model_name, server_token = get_model_settings(version, environ)
    payload = {
        "model": model_name,
        "messages": list(messages),
        "temperature": 0.4,
        "stream": False,
    }
    headers = {"Content-Type": "application/json", "Accept": "application/json"}
    if server_token:
        headers["Authorization"] = "Bearer " + server_token

    request = urllib.request.Request(
        base_url + "/chat/completions",
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            result = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        # Do not expose provider response bodies, credentials or internal URLs.
        raise ModelGatewayError(
            "O servidor do modelo não conseguiu concluir a resposta."
        ) from exc
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        raise ModelGatewayError(
            "Não foi possível alcançar o modelo LIMAN-1."
        ) from exc

    try:
        answer = result["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError) as exc:
        raise ModelGatewayError(
            "O servidor do modelo retornou uma resposta em formato inesperado."
        ) from exc

    if not isinstance(answer, str) or not answer.strip():
        raise ModelGatewayError("O modelo retornou uma resposta vazia.")
    return answer.strip()
