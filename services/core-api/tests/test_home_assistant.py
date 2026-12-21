import asyncio
import json
from functools import partial

import httpx
import pytest

from app.integrations import home_assistant
from app.integrations.home_assistant import HomeAssistantClient


@pytest.fixture
def mock_home_assistant(monkeypatch):
    """Substitui a rede por respostas em memória e guarda as requisições."""

    def install(response: httpx.Response) -> list[httpx.Request]:
        requests: list[httpx.Request] = []

        def handler(request: httpx.Request) -> httpx.Response:
            requests.append(request)
            return response

        monkeypatch.setattr(
            home_assistant.httpx,
            "AsyncClient",
            partial(httpx.AsyncClient, transport=httpx.MockTransport(handler)),
        )
        return requests

    return install


@pytest.fixture
def client() -> HomeAssistantClient:
    return HomeAssistantClient(base_url="http://ha.test:8123", token="token-falso")


def test_call_service_sends_token_and_entity(mock_home_assistant, client):
    requests = mock_home_assistant(httpx.Response(200, json=[]))

    asyncio.run(client.call_service("light", "turn_on", "light.sala"))

    assert len(requests) == 1
    assert requests[0].method == "POST"
    assert str(requests[0].url) == "http://ha.test:8123/api/services/light/turn_on"
    assert requests[0].headers["Authorization"] == "Bearer token-falso"
    assert json.loads(requests[0].content) == {"entity_id": "light.sala"}


def test_get_state_returns_the_parsed_body(mock_home_assistant, client):
    requests = mock_home_assistant(httpx.Response(200, json={"state": "on"}))

    assert asyncio.run(client.get_state("light.sala")) == {"state": "on"}
    assert requests[0].url.path == "/api/states/light.sala"


def test_home_assistant_error_is_not_swallowed(mock_home_assistant, client):
    mock_home_assistant(httpx.Response(401))

    with pytest.raises(httpx.HTTPStatusError):
        asyncio.run(client.call_service("light", "turn_on", "light.sala"))
