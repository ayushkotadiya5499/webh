"""Health-check endpoint."""

from __future__ import annotations

from fastapi import APIRouter, Request

from app.core.config import get_settings
from app.schemas.chat import HealthResponse

router = APIRouter(prefix="/api/v1", tags=["health"])


@router.get("/health", response_model=HealthResponse, summary="Health check")
async def health(request: Request) -> HealthResponse:
    settings = get_settings()
    service = getattr(request.app.state, "groq_service", None)
    groq_status = "configured" if service is not None and service.is_configured() else "unconfigured"

    return HealthResponse(
        status="ok",
        service=f"{settings.app_name}:{groq_status}",
        version=settings.app_version,
    )