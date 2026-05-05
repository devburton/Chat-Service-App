import pytest
from starlette.websockets import WebSocketDisconnect


def test_ws_invalid_room(client):
    with pytest.raises(WebSocketDisconnect) as exc:
        with client.websocket_connect("/ws/999/alice") as ws:
            ws.receive_text()
    assert exc.value.code == 4004


def test_ws_send_message(client):
    room = client.post("/rooms", json={"name": "general"}).json()
    with client.websocket_connect(f"/ws/{room['id']}/alice") as ws:
        ws.send_text("hello")
        data = ws.receive_json()
        assert data["event"] == "message"
        assert data["username"] == "alice"
        assert data["content"] == "hello"


def test_ws_message_persisted(client):
    room = client.post("/rooms", json={"name": "general"}).json()
    with client.websocket_connect(f"/ws/{room['id']}/alice") as ws:
        ws.send_text("hello")
        ws.receive_json()

    messages = client.get(f"/rooms/{room['id']}/messages").json()
    assert len(messages) == 1
    assert messages[0]["content"] == "hello"


def test_ws_join_event_broadcast(client):
    room = client.post("/rooms", json={"name": "general"}).json()
    with client.websocket_connect(f"/ws/{room['id']}/alice") as ws1:
        with client.websocket_connect(f"/ws/{room['id']}/bob") as ws2:
            data = ws1.receive_json()
            assert data["event"] == "join"
            assert data["username"] == "bob"
