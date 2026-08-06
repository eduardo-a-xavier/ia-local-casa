"""Cliente da API local do Home Assistant.

O core-api nunca fala com dispositivos diretamente — sempre através desta
API do HA, usando um token de um usuário HA dedicado e NÃO-admin (ver
docs/security.md). Implementação real fica para a Fase 4; aqui só o
formato do client, para as camadas de cima (app/llm/tools.py, app/api/) já
poderem ser desenhadas contra essa interface.
"""

import httpx

from app.core.config import settings


class HomeAssistantClient:
    def __init__(self, base_url: str | None = None, token: str | None = None):
        self.base_url = base_url or settings.home_assistant_url
        self.token = token or settings.home_assistant_token

    def _headers(self) -> dict:
        return {
            "Authorization": f"Bearer {self.token}",
            "Content-Type": "application/json",
        }

    async def call_service(self, domain: str, service: str, entity_id: str) -> None:
        """Chama um serviço do HA (ex.: domain="light", service="turn_on").

        Quem decide SE esta chamada pode acontecer é app/llm/tools.py
        (allow-list), não este client. Este client apenas executa o que já
        foi validado.
        """
        async with httpx.AsyncClient(base_url=self.base_url, headers=self._headers()) as client:
            response = await client.post(
                f"/api/services/{domain}/{service}",
                json={"entity_id": entity_id},
            )
            response.raise_for_status()

    async def get_state(self, entity_id: str) -> dict:
        async with httpx.AsyncClient(base_url=self.base_url, headers=self._headers()) as client:
            response = await client.get(f"/api/states/{entity_id}")
            response.raise_for_status()
            return response.json()


home_assistant_client = HomeAssistantClient()
