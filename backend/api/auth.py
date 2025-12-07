from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import os

from core.auth import create_access_token

router = APIRouter(prefix="/auth", tags=["auth"])


class LoginRequest(BaseModel):
    username: str
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


# Credenciais do ambiente (configurar no .env ou AWS Secrets Manager)
ADMIN_USER = os.getenv("ADMIN_USERNAME", "fcj_admin")
ADMIN_PASS = os.getenv("ADMIN_PASSWORD", "")

if not ADMIN_PASS:
    raise RuntimeError(
        "ADMIN_PASSWORD não configurada. Defina no .env ou variáveis de ambiente."
    )


@router.post("/login", response_model=TokenResponse)
async def login(payload: LoginRequest):
    """Autenticação admin - credenciais via variáveis de ambiente."""
    if payload.username != ADMIN_USER or payload.password != ADMIN_PASS:
        raise HTTPException(status_code=401, detail="Credenciais inválidas")

    token = create_access_token(subject=payload.username)
    return TokenResponse(access_token=token)
