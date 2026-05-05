from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine
from app import models
from app.routers import rooms, websocket

models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Real-Time Chat Service",
    description="A low-latency chat API using WebSockets and REST endpoints.",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(rooms.router)
app.include_router(websocket.router)


@app.get("/")
def root():
    return {"message": "Chat Service is running"}
