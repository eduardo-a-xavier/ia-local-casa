"""WebSocket de chat com streaming — usado pelo painel web para respostas
token a token. Implementação real fica para a Fase 1/3.
"""

from fastapi import APIRouter, WebSocket

router = APIRouter(tags=["ws"])


@router.websocket("/ws/chat")
async def chat_stream(websocket: WebSocket) -> None:
    await websocket.accept()
    await websocket.send_json(
        {"error": "Streaming de chat é Fase 1/3 — ver docs/roadmap.md"}
    )
    await websocket.close()
