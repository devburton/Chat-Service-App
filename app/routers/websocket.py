import json
from datetime import datetime, timezone
from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Room, Message
from app import manager

router = APIRouter()


@router.websocket("/ws/{room_id}/{username}")
async def chat(room_id: int, username: str, ws: WebSocket, db: Session = Depends(get_db)):
    room = db.query(Room).filter(Room.id == room_id).first()
    if not room:
        await ws.close(code=4004)
        return

    await manager.add(room_id, ws)
    room.active_users = manager.count(room_id)
    db.commit()

    await manager.broadcast(room_id, json.dumps({
        "event": "join",
        "username": username,
        "active_users": room.active_users
    }), skip=ws)

    try:
        while True:
            text = await ws.receive_text()

            msg = Message(
                room_id=room_id,
                username=username,
                content=text,
                timestamp=datetime.now(timezone.utc)
            )
            db.add(msg)
            db.commit()
            db.refresh(msg)

            data = json.dumps({
                "event": "message",
                "id": msg.id,
                "username": username,
                "content": text,
                "timestamp": msg.timestamp.isoformat()
            })
            await ws.send_text(data)
            await manager.broadcast(room_id, data, skip=ws)

    except WebSocketDisconnect:
        manager.remove(room_id, ws)
        room = db.query(Room).filter(Room.id == room_id).first()
        if room:
            room.active_users = manager.count(room_id)
            db.commit()

        await manager.broadcast(room_id, json.dumps({
            "event": "leave",
            "username": username,
            "active_users": manager.count(room_id)
        }))
