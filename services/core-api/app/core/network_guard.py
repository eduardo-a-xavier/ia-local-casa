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
"""

import ipaddress

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse

from app.core.config import settings


class NetworkGuardMiddleware(BaseHTTPMiddleware):
    def __init__(self, app):
        super().__init__(app)
        self._allowed_networks = [
            ipaddress.ip_network(settings.lan_cidr),
            ipaddress.ip_network(settings.wireguard_cidr),
        ]

    async def dispatch(self, request: Request, call_next):
        if request.url.path == "/health":
            # liberado para healthcheck do Docker (loopback do container),
            # não expõe nada sensível.
            return await call_next(request)

        client_host = request.client.host if request.client else None

        if client_host is None or not self._is_allowed(client_host):
            return JSONResponse(
                status_code=403,
                content={"detail": "Origem fora da LAN/VPN autorizada"},
            )

        return await call_next(request)

    def _is_allowed(self, client_host: str) -> bool:
        try:
            client_ip = ipaddress.ip_address(client_host)
        except ValueError:
            return False
        return any(client_ip in network for network in self._allowed_networks)
