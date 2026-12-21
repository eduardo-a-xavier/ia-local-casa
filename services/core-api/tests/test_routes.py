import pytest


@pytest.mark.parametrize(
    ("path", "payload"),
    [
        ("/auth/login", {"username": "morador", "password": "qualquer"}),
        ("/chat", {"message": "olá"}),
        ("/voice/transcript", {"transcript": "acende a luz", "device_id": "sala"}),
    ],
)
def test_pending_endpoints_answer_501(lan_client, path, payload):
    response = lan_client.post(path, json=payload)

    assert response.status_code == 501
    assert "docs/roadmap.md" in response.json()["detail"]


def test_chat_without_message_is_rejected(lan_client):
    assert lan_client.post("/chat", json={"source": "web"}).status_code == 422
