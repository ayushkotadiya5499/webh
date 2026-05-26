"""API tests for the chatbot backend."""

from __future__ import annotations

from collections.abc import Iterator

from fastapi.testclient import TestClient

from app.main import app
from app.schemas.chat import ChatMessage, ChatResponse, TokenUsage


class StubRunner:
    async def ainvoke(self, request):  # noqa: ANN001 - test stub
        return ChatResponse(
            message=ChatMessage(role="assistant", content="Stubbed reply"),
            model="stub-model",
            usage=TokenUsage(prompt_tokens=4, completion_tokens=6, total_tokens=10),
        )

    def stream_reply(self, request) -> Iterator[str]:  # noqa: ANN001 - test stub
        yield "Stubbed "
        yield "streaming "
        yield "reply"


class StubService:
    def ensure_ready(self) -> None:
        return None

    def is_configured(self) -> bool:
        return True


def test_health_endpoint_returns_ok() -> None:
    with TestClient(app) as client:
        response = client.get("/api/v1/health")

    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "ok"
    assert payload["version"] == "0.1.0"


def test_chat_endpoint_returns_response_when_runner_is_stubbed() -> None:
    with TestClient(app) as client:
        client.app.state.chat_runner = StubRunner()
        response = client.post(
            "/api/v1/chat",
            json={
                "messages": [
                    {"role": "user", "content": "Hello, chatbot."},
                ]
            },
        )

    assert response.status_code == 200
    payload = response.json()
    assert payload["message"]["role"] == "assistant"
    assert payload["message"]["content"] == "Stubbed reply"
    assert payload["model"] == "stub-model"
    assert payload["usage"]["total_tokens"] == 10


def test_chat_endpoint_returns_503_when_groq_is_not_configured() -> None:
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/chat",
            json={
                "messages": [
                    {"role": "user", "content": "Are you there?"},
                ]
            },
        )

    assert response.status_code == 503
    assert "GROQ_API_KEY" in response.json()["detail"]


def test_streaming_chat_endpoint_returns_sse_payload() -> None:
    with TestClient(app) as client:
        client.app.state.chat_runner = StubRunner()
        client.app.state.groq_service = StubService()
        response = client.post(
            "/api/v1/chat?stream=true",
            json={
                "messages": [
                    {"role": "user", "content": "Stream this reply."},
                ]
            },
        )

    assert response.status_code == 200
    assert response.headers["content-type"].startswith("text/event-stream")
    assert "data: Stubbed " in response.text
    assert "data: [DONE]" in response.text