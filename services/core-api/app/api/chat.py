"""Endpoint de chat — usado tanto pelo painel web/chat remoto quanto,
internamente, pelo voice-gateway (ver docs/architecture.md: um único ponto
de entrada de conversa para as 3 interfaces).

Implementação real (chamada ao Ollama, streaming, execução de tool-calls
validadas) fica para a Fase 1. Aqui só o contrato da rota.
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(prefix="/chat", tags=["chat"])


class ChatRequest(BaseModel):
    message: str
    source: str = "web"  # "voice" | "web" | "chat"


class ChatResponse(BaseModel):
    reply: str


@router.post("", response_model=ChatResponse)
async def chat(payload: ChatRequest) -> ChatResponse:
    raise HTTPException(
        status_code=501,
        detail="Integração com Ollama é Fase 1 — ver docs/roadmap.md",
    )
