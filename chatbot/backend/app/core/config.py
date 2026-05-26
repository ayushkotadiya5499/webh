"""Application configuration for the chatbot backend."""

from __future__ import annotations

from functools import lru_cache
from typing import Any

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


def _default_cors_origins() -> list[str]:
    return [
        "http://localhost:4001",
        "http://127.0.0.1:4001",
    ]


class Settings(BaseSettings):
    """Typed application settings loaded from environment variables."""

    model_config = SettingsConfigDict(env_file=None, extra="ignore", case_sensitive=False)

    app_name: str = "Chatbot API"
    app_version: str = "0.1.0"      #
    api_v1_prefix: str = "/api/v1"

    groq_api_key: str | None = Field(default="GROQ_API_KEY", alias="GROQ_API_KEY")
    groq_model: str = Field(default="llama-3.1-8b-instant", alias="GROQ_MODEL")
    groq_temperature: float = Field(default=0.3, alias="GROQ_TEMPERATURE")
    groq_max_tokens: int = Field(default=1024, alias="GROQ_MAX_TOKENS")

    cors_origins: list[str] = Field(default_factory=_default_cors_origins, alias="CORS_ORIGINS")

    @field_validator("cors_origins", mode="before")
    @classmethod
    def parse_cors_origins(cls, value: Any) -> list[str]:
        if value is None:
            return _default_cors_origins()
        if isinstance(value, str):
            parsed = [origin.strip() for origin in value.split(",")]
            return [origin for origin in parsed if origin]
        if isinstance(value, (list, tuple, set)):
            return [str(origin).strip() for origin in value if str(origin).strip()]
        return _default_cors_origins()

    @field_validator("groq_temperature")
    @classmethod
    def validate_temperature(cls, value: float) -> float:
        if not 0.0 <= value <= 2.0:
            raise ValueError("groq_temperature must be between 0.0 and 2.0")
        return value

    @field_validator("groq_max_tokens")
    @classmethod
    def validate_max_tokens(cls, value: int) -> int:
        if value < 1:
            raise ValueError("groq_max_tokens must be greater than zero")
        return value


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return a cached Settings instance."""

    return Settings()


def reset_settings_cache() -> None:
    """Clear cached configuration for tests."""

    get_settings.cache_clear()