from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Room, Message, RoomCreate, RoomSchema, MessageSchema

router = APIRouter(prefix="/rooms", tags=["rooms"])


@router.post("", response_model=RoomSchema, status_code=201)
def create_room(body: RoomCreate, db: Session = Depends(get_db)):
    if db.query(Room).filter(Room.name == body.name).first():
        raise HTTPException(status_code=409, detail="Room name already taken")
    room = Room(name=body.name)
    db.add(room)
    db.commit()
    db.refresh(room)
    return room


@router.get("", response_model=list[RoomSchema])
def get_rooms(db: Session = Depends(get_db)):
    return db.query(Room).all()


@router.get("/{room_id}", response_model=RoomSchema)
def get_room(room_id: int, db: Session = Depends(get_db)):
    room = db.query(Room).filter(Room.id == room_id).first()
    if not room:
        raise HTTPException(status_code=404, detail="Room not found")
    return room


@router.post("/{room_id}/join")
def join_room(room_id: int, username: str = Query(...), db: Session = Depends(get_db)):
    room = db.query(Room).filter(Room.id == room_id).first()
    if not room:
        raise HTTPException(status_code=404, detail="Room not found")
    return {
        "message": f"Connect to ws://localhost:8000/ws/{room_id}/{username}",
        "room_id": room_id,
        "username": username
    }


@router.get("/{room_id}/messages", response_model=list[MessageSchema])
def get_messages(
    room_id: int,
    limit: int = Query(50),
    offset: int = Query(0),
    db: Session = Depends(get_db)
):
    if not db.query(Room).filter(Room.id == room_id).first():
        raise HTTPException(status_code=404, detail="Room not found")

    return (
        db.query(Message)
        .filter(Message.room_id == room_id)
        .order_by(Message.timestamp)
        .offset(offset)
        .limit(limit)
        .all()
    )


@router.delete("/{room_id}", status_code=204)
def delete_room(room_id: int, db: Session = Depends(get_db)):
    room = db.query(Room).filter(Room.id == room_id).first()
    if not room:
        raise HTTPException(status_code=404, detail="Room not found")
    db.delete(room)
    db.commit()
