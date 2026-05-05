# Chat-Service-App

A real-time chat service built with FastAPI (WebSockets + REST endpoints) and a React/Vite frontend. Rooms, messages, and presence are persisted to SQLite.

## Tech stack

- Backend: FastAPI, Uvicorn, SQLAlchemy, SQLite
- Frontend: React 19, Vite
- Tests: pytest, FastAPI TestClient

## Local development

Backend:

    python -m venv venv
    venv/Scripts/activate
    pip install -r requirements.txt
    uvicorn main:app --reload

API runs at http://localhost:8000. Swagger docs at /docs.

Frontend:

    cd frontend
    npm install
    npm run dev

UI runs at http://localhost:5173.

Tests:

    pytest
