"""Consulta de estado de dispositivos (para o painel web mostrar luzes
etc.) — só leitura via app/integrations/home_assistant.py, nunca escrita
direta fora da allow-list de app/llm/tools.py.

Implementação real fica para a Fase 4. Aqui só o contrato da rota.
"""

from fastapi import APIRouter, HTTPException

router = APIRouter(prefix="/devices", tags=["devices"])


@router.get("")
async def list_devices() -> list[dict]:
    raise HTTPException(
        status_code=501,
        detail="Integração com Home Assistant é Fase 4 — ver docs/roadmap.md",
    )
