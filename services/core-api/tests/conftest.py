"""Fixtures compartilhadas. Nada aqui precisa de Ollama, GPU ou Home Assistant.

As variáveis são definidas antes de importar `app`, porque as configurações
são lidas uma única vez, na importação de app/core/config.py.
"""

import os

os.environ.update(
    LAN_CIDR="192.168.1.0/24",
    WIREGUARD_CIDR="10.10.0.0/24",
    DATABASE_URL="sqlite://",
    JWT_SECRET_KEY="chave-falsa-usada-somente-nos-testes",
    JWT_ACCESS_TOKEN_EXPIRE_MINUTES="30",
    JWT_REFRESH_TOKEN_EXPIRE_DAYS="14",
)

import pytest  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402

from app.main import app  # noqa: E402

LAN_IP = "192.168.1.50"
VPN_IP = "10.10.0.2"
OUTSIDE_IP = "203.0.113.7"  # faixa reservada para documentação (RFC 5737)


@pytest.fixture
def client_from():
    """Cria um cliente HTTP/WebSocket que parece vir do IP informado."""

    def make(ip: str) -> TestClient:
        return TestClient(app, client=(ip, 50000))

    return make


@pytest.fixture
def lan_client(client_from) -> TestClient:
    return client_from(LAN_IP)
