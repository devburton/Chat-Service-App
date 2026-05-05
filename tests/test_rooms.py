def test_create_room(client):
    res = client.post("/rooms", json={"name": "general"})
    assert res.status_code == 201
    data = res.json()
    assert data["name"] == "general"
    assert data["active_users"] == 0


def test_create_duplicate_room(client):
    client.post("/rooms", json={"name": "general"})
    res = client.post("/rooms", json={"name": "general"})
    assert res.status_code == 409


def test_list_rooms(client):
    client.post("/rooms", json={"name": "general"})
    client.post("/rooms", json={"name": "random"})
    res = client.get("/rooms")
    assert res.status_code == 200
    names = [r["name"] for r in res.json()]
    assert names == ["general", "random"]


def test_get_room_not_found(client):
    res = client.get("/rooms/999")
    assert res.status_code == 404


def test_delete_room(client):
    created = client.post("/rooms", json={"name": "general"}).json()
    res = client.delete(f"/rooms/{created['id']}")
    assert res.status_code == 204
    assert client.get(f"/rooms/{created['id']}").status_code == 404


def test_get_room(client):
    created = client.post("/rooms", json={"name": "general"}).json()
    res = client.get(f"/rooms/{created['id']}")
    assert res.status_code == 200
    assert res.json()["name"] == "general"


def test_delete_room_not_found(client):
    res = client.delete("/rooms/999")
    assert res.status_code == 404


def test_get_messages_empty(client):
    created = client.post("/rooms", json={"name": "general"}).json()
    res = client.get(f"/rooms/{created['id']}/messages")
    assert res.status_code == 200
    assert res.json() == []
