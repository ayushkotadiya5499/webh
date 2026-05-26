"""FastAPI application entrypoint for the chatbot backend."""

from __future__ import annotations

from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.routes.chat import router as chat_router
from app.api.routes.health import router as health_router
from app.core.config import get_settings
from app.core.cors import configure_cors
from app.graph.conversation_graph import ConversationGraphRunner
from app.services.groq_service import GroqService


@asynccontextmanager
async def lifespan(application: FastAPI):
    settings = get_settings()
    groq_service = GroqService(settings)
    application.state.settings = settings
    application.state.groq_service = groq_service
    application.state.chat_runner = ConversationGraphRunner(groq_service)
    yield


settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
)

configure_cors(app, settings)
app.include_router(health_router)
app.include_router(chat_router)


@app.get("/", include_in_schema=False)
async def root() -> dict[str, str]:
    return {
        "service": settings.app_name,
        "status": "running",
        "docs": "/docs",
        "health": "/api/v1/health",
        "chat": "/api/v1/chat",
    }