"""Groq provider integration used by the conversation graph."""

from __future__ import annotations

import asyncio
from collections.abc import Iterator
from typing import Any

from app.core.config import Settings, get_settings
from app.schemas.chat import ChatMessage, ChatRequest, ChatResponse, TokenUsage


class GroqServiceError(RuntimeError):
    """Base class for provider-related errors."""


class GroqNotConfiguredError(GroqServiceError):
    """Raised when the Groq API key is missing."""


class GroqService:
    """Thin wrapper around the Groq client with app-level defaults."""

    def __init__(self, settings: Settings | None = None) -> None:
        self._settings = settings or get_settings()
        self._client: Any | None = None

    @property
    def settings(self) -> Settings:
        return self._settings

    def is_configured(self) -> bool:
        return bool(self._settings.groq_api_key)

    def ensure_ready(self) -> None:
        if not self.is_configured():
            raise GroqNotConfiguredError(
                "GROQ_API_KEY is not configured. Set the environment variable to enable chat responses."
            )

    def _build_client(self) -> Any:
        self.ensure_ready()

        if self._client is not None:
            return self._client

        try:
            from groq import Groq
        except ImportError as exc:  # pragma: no cover - dependency issue
            raise GroqServiceError("The 'groq' package is not installed.") from exc

        self._client = Groq(api_key=self._settings.groq_api_key)
        return self._client

    def _build_messages(self, request: ChatRequest) -> list[dict[str, str]]:
        return [{"role": message.role, "content": message.content} for message in request.messages]

    def _request_temperature(self, request: ChatRequest) -> float:
        return request.temperature if request.temperature is not None else self._settings.groq_temperature

    def _request_max_tokens(self, request: ChatRequest) -> int:
        return request.max_tokens if request.max_tokens is not None else self._settings.groq_max_tokens

    def _extract_content(self, completion: Any) -> str:
        choice = completion.choices[0] if getattr(completion, "choices", None) else None
        if choice is None:
            return ""
        message = getattr(choice, "message", None)
        if message is None:
            return ""
        content = getattr(message, "content", None)
        return content or ""

    def _extract_usage(self, completion: Any) -> TokenUsage | None:
        usage = getattr(completion, "usage", None)
        if usage is None:
            return None

        return TokenUsage(
            prompt_tokens=getattr(usage, "prompt_tokens", None),
            completion_tokens=getattr(usage, "completion_tokens", None),
            total_tokens=getattr(usage, "total_tokens", None),
        )

    def _invoke_completion(self, request: ChatRequest) -> ChatResponse:
        client = self._build_client()
        completion = client.chat.completions.create(
            model=self._settings.groq_model,
            messages=self._build_messages(request),
            temperature=self._request_temperature(request),
            max_tokens=self._request_max_tokens(request),
        )
        content = self._extract_content(completion).strip()
        if not content:
            raise GroqServiceError("Groq returned an empty assistant response.")
        return ChatResponse(
            message=ChatMessage(role="assistant", content=content),
            model=self._settings.groq_model,
            usage=self._extract_usage(completion),
        )

    async def generate_reply(self, request: ChatRequest) -> ChatResponse:
        """Generate a full assistant response."""

        return await asyncio.to_thread(self._invoke_completion, request)

    def stream_reply(self, request: ChatRequest) -> Iterator[str]:
        """Yield response text chunks for Server-Sent Events or chunked responses."""

        client = self._build_client()
        stream = client.chat.completions.create(
            model=self._settings.groq_model,
            messages=self._build_messages(request),
            temperature=self._request_temperature(request),
            max_tokens=self._request_max_tokens(request),
            stream=True,
        )

        for chunk in stream:
            choices = getattr(chunk, "choices", None)
            if not choices:
                continue
            delta = getattr(choices[0], "delta", None)
            if delta is None:
                continue
            content = getattr(delta, "content", None)
            if content:
                yield content