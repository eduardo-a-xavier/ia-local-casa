"""Restringe toda requisição à LAN doméstica ou à sub-rede WireGuard.

Esta checagem roda ANTES de qualquer verificação de login (ver
app/main.py). As duas checagens são independentes e ambas obrigatórias:
estar na rede certa não dispensa login, e ter um JWT válido não dispensa
estar na rede certa. Ver docs/security.md.

NOTA (Fase 0): esta versão lê `request.client.host` diretamente, o que
funciona sem proxy na frente. Na Fase 3, com o Caddy como reverse proxy,
isso passa a ser o IP interno do container do Caddy — será necessário ler
`X-Forwarded-For` de forma segura (só confiando nele quando a conexão
TCP real vier do próprio Caddy) antes de colocar isso em produção.

É um middleware ASGI puro, e não um `BaseHTTPMiddleware`, porque este
último só intercepta HTTP: conexões WebSocket passariam sem checagem.
"""

import ipaddress

from starlette.responses import JSONResponse
from starlette.types import ASGIApp, Receive, Scope, Send
from starlette.websockets import WebSocket

from app.core.config import settings


class NetworkGuardMiddleware:
    def __init__(self, app: ASGIApp) -> None:
        self.app = app
        self._allowed_networks = [
            ipaddress.ip_network(settings.lan_cidr),
            ipaddress.ip_network(settings.wireguard_cidr),
        ]

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        # "lifespan" não tem cliente: é o próprio servidor subindo/descendo.
        if scope["type"] not in ("http", "websocket"):
            await self.app(scope, receive, send)
            return

        # /health é liberado para healthcheck do Docker (loopback do
        # container), não expõe nada sensível.
        is_health = scope["type"] == "http" and scope["path"] == "/health"
        client = scope.get("client")

        if is_health or (client is not None and self._is_allowed(client[0])):
            await self.app(scope, receive, send)
            return

        if scope["type"] == "websocket":
            # Fechar antes do accept faz o servidor recusar o handshake (403).
            await WebSocket(scope, receive, send).close(code=1008)
            return

        response = JSONResponse(
            status_code=403,
            content={"detail": "Origem fora da LAN/VPN autorizada"},
        )
        await response(scope, receive, send)

    def _is_allowed(self, client_host: str) -> bool:
        try:
            client_ip = ipaddress.ip_address(client_host)
        except ValueError:
            return False
        return any(client_ip in network for network in self._allowed_networks)
