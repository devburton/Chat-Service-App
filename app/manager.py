from fastapi import WebSocket

# keeps track of who is connected to which room
connections: dict = {}


async def add(room_id, ws: WebSocket):
    await ws.accept()
    if room_id not in connections:
        connections[room_id] = []
    connections[room_id].append(ws)


def remove(room_id, ws):
    if room_id in connections:
        connections[room_id].remove(ws)
        if not connections[room_id]:
            del connections[room_id]


async def broadcast(room_id, msg, skip=None):
    for c in connections.get(room_id, []):
        if c != skip:
            await c.send_text(msg)


def count(room_id):
    return len(connections.get(room_id, []))
