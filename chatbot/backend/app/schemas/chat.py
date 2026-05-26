"""Typed request and response models for the chat API."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Literal

from pydantic import BaseModel, Field, field_validator


ChatRole = Literal["system", "user", "assistant", "tool"]


class ChatMessage(BaseModel):
    """A single message in a chat transcript."""

    role: ChatRole
    content: str = Field(min_length=1, max_length=32_768)

    @field_validator("content")
    @classmethod
    def strip_content(cls, value: str) -> str:
        stripped = value.strip()
        if not stripped:
            raise ValueError("message content cannot be empty")
        return stripped


class ChatRequest(BaseModel):
    """Incoming chat payload."""

    messages: list[ChatMessage] = Field(min_length=1)
    temperature: float | None = Field(default=None, ge=0.0, le=2.0)
    max_tokens: int | None = Field(default=None, ge=1, le=16_384)
    session_id: str | None = Field(default=None, max_length=128)

    @field_validator("messages")
    @classmethod
    def validate_message_roles(cls, value: list[ChatMessage]) -> list[ChatMessage]:
        if not value:
            raise ValueError("at least one message is required")
        if value[-1].role != "user":
            raise ValueError("the final message in the conversation must be from the user")
        return value


class TokenUsage(BaseModel):
    """Token accounting returned by the provider when available."""

    prompt_tokens: int | None = Field(default=None, ge=0)
    completion_tokens: int | None = Field(default=None, ge=0)
    total_tokens: int | None = Field(default=None, ge=0)


class ChatResponse(BaseModel):
    """Normalized response returned to API consumers."""

    message: ChatMessage
    model: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    usage: TokenUsage | None = None


class HealthResponse(BaseModel):
    """Simple health-check payload."""

    status: str
    service: str
    version: str