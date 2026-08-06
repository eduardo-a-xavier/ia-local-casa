"""Endpoint chamado pelo voice-gateway após transcrever a fala (STT) — o
texto entra aqui e segue o mesmo caminho de app/api/chat.py. Ver
docs/architecture.md para o fluxo completo de uma pergunta de voz.

Implementação real fica para a Fase 2. Aqui só o contrato da rota.
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(prefix="/voice", tags=["voice"])


class VoiceTranscriptRequest(BaseModel):
    transcript: str
    device_id: str


class VoiceReplyResponse(BaseModel):
    reply_text: str


@router.post("/transcript", response_model=VoiceReplyResponse)
async def submit_transcript(payload: VoiceTranscriptRequest) -> VoiceReplyResponse:
    raise HTTPException(
        status_code=501,
        detail="Pipeline de voz é Fase 2 — ver docs/roadmap.md",
    )
