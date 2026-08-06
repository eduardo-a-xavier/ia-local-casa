"""Cliente HTTP do core-api — o voice-gateway é só um cliente autenticado
do core-api, igual ao web-panel (ver docs/architecture.md). Não implementa
sua própria lógica de autorização.
"""

import httpx

from app.config import CORE_API_URL


async def submit_transcript(transcript: str, device_id: str) -> str:
    async with httpx.AsyncClient(base_url=CORE_API_URL) as client:
        response = await client.post(
            "/voice/transcript",
            json={"transcript": transcript, "device_id": device_id},
        )
        response.raise_for_status()
        return response.json()["reply_text"]
