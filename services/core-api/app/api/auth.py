"""Login das 2 contas autorizadas. Sem endpoint de auto-cadastro de propósito.

Implementação completa (verificação de senha, emissão de JWT, refresh,
revogação de sessão) fica para a Fase 3. Aqui só o contrato da rota.
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(prefix="/auth", tags=["auth"])


class LoginRequest(BaseModel):
    username: str
    password: str


class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"  # noqa: S105


@router.post("/login", response_model=TokenResponse)
async def login(payload: LoginRequest) -> TokenResponse:
    raise HTTPException(
        status_code=501,
        detail="Login real é Fase 3 — ver docs/roadmap.md",
    )
