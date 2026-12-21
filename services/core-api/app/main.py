from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api import auth, chat, devices, voice, ws
from app.core.network_guard import NetworkGuardMiddleware
from app.db.session import engine
from app.models.base import Base


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title="ia-local-casa core-api", lifespan=lifespan)

# Restrição de rede (LAN/VPN) roda antes de qualquer autenticação — ver
# app/core/network_guard.py.
app.add_middleware(NetworkGuardMiddleware)

app.include_router(auth.router)
app.include_router(chat.router)
app.include_router(voice.router)
app.include_router(devices.router)
app.include_router(ws.router)


@app.get("/health")
async def health() -> dict:
    return {"status": "ok"}
