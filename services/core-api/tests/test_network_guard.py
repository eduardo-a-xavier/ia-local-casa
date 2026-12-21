import pytest
from starlette.websockets import WebSocketDisconnect

from app.core.network_guard import NetworkGuardMiddleware
from tests.conftest import LAN_IP, OUTSIDE_IP, VPN_IP


def test_health_is_reachable_from_any_origin(client_from):
    response = client_from(OUTSIDE_IP).get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_http_from_outside_is_blocked(client_from):
    response = client_from(OUTSIDE_IP).get("/devices")

    assert response.status_code == 403


@pytest.mark.parametrize("ip", [LAN_IP, VPN_IP])
def test_http_from_lan_or_vpn_reaches_the_route(client_from, ip):
    # 501 vem da própria rota: prova que a requisição passou pelo guard.
    assert client_from(ip).get("/devices").status_code == 501


def test_forwarded_header_does_not_bypass_the_guard(client_from):
    response = client_from(OUTSIDE_IP).get("/devices", headers={"X-Forwarded-For": LAN_IP})

    assert response.status_code == 403


def test_websocket_from_outside_is_rejected(client_from):
    with pytest.raises(WebSocketDisconnect) as error:
        with client_from(OUTSIDE_IP).websocket_connect("/ws/chat"):
            pass

    assert error.value.code == 1008


def test_websocket_from_lan_is_accepted(lan_client):
    with lan_client.websocket_connect("/ws/chat") as websocket:
        assert "error" in websocket.receive_json()


@pytest.mark.parametrize("host", ["", "testclient", "192.168.1", "192.168.2.1", "10.10.1.1"])
def test_invalid_or_neighbour_addresses_are_not_allowed(host):
    assert NetworkGuardMiddleware(app=None)._is_allowed(host) is False
