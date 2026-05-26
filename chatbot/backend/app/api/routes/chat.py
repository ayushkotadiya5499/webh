"""Chat completion endpoints."""

from __future__ import annotations

from collections.abc import Iterator

from fastapi import APIRouter, HTTPException, Request, status
from fastapi.responses import StreamingResponse

from app.schemas.chat import ChatRequest, ChatResponse
from app.services.groq_service import GroqNotConfiguredError

router = APIRouter(prefix="/api/v1", tags=["chat"])


def _get_runner(request: Request):
    runner = getattr(request.app.state, "chat_runner", None)
    if runner is None:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Conversation runner is not available.",
        )
    return runner


def _get_service(request: Request):
    service = getattr(request.app.state, "groq_service", None)
    if service is None:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Groq service is not available.",
        )
    return service


def _stream_sse(chunks: Iterator[str]) -> Iterator[str]:
    for chunk in chunks:
        yield f"data: {chunk}\n\n"
    yield "data: [DONE]\n\n"


@router.post("/chat", response_model=ChatResponse, summary="Generate a chatbot reply")
async def chat(
    request: Request,
    payload: ChatRequest,
    stream: bool = False,
) -> ChatResponse | StreamingResponse:
    runner = _get_runner(request)
    service = _get_service(request)

    if stream:
        try:
            service.ensure_ready()
        except GroqNotConfiguredError as exc:
            raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail=str(exc)) from exc

        response = StreamingResponse(
            _stream_sse(runner.stream_reply(payload)),
            media_type="text/event-stream",
            headers={
                "Cache-Control": "no-cache",
                "X-Accel-Buffering": "no",
            },
        )
        return response

    try:
        return await runner.ainvoke(payload)
    except GroqNotConfiguredError as exc:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail=str(exc)) from exc