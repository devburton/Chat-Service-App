from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from pydantic import BaseModel
from app.database import Base


class Room(Base):
    __tablename__ = "rooms"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    active_users = Column(Integer, default=0)

    messages = relationship("Message", back_populates="room", cascade="all, delete-orphan")


class Message(Base):
    __tablename__ = "messages"

    id = Column(Integer, primary_key=True, index=True)
    room_id = Column(Integer, ForeignKey("rooms.id"), nullable=False)
    username = Column(String(50), nullable=False)
    content = Column(Text, nullable=False)
    timestamp = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    room = relationship("Room", back_populates="messages")


class RoomCreate(BaseModel):
    name: str

class RoomSchema(BaseModel):
    id: int
    name: str
    created_at: datetime
    active_users: int
    model_config = {"from_attributes": True}

class MessageSchema(BaseModel):
    id: int
    room_id: int
    username: str
    content: str
    timestamp: datetime
    model_config = {"from_attributes": True}
