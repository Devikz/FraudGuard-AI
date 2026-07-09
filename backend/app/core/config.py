from __future__ import annotations

from functools import lru_cache
from typing import Optional

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime settings read from environment variables.

    Local values can be exported in the shell, configured in Docker Compose,
    loaded from the root `.env` file via app-local symlinks, or managed by a host.
    """

    database_url: Optional[str] = Field(default=None, alias="DATABASE_URL")
    openai_api_key: Optional[str] = Field(default=None, alias="OPENAI_API_KEY")
    langsmith_tracing: str = Field(default="true", alias="LANGSMITH_TRACING")
    langsmith_endpoint: str = Field(
        default="https://api.smith.langchain.com",
        alias="LANGSMITH_ENDPOINT",
    )
    langsmith_api_key: Optional[str] = Field(default=None, alias="LANGSMITH_API_KEY")
    langsmith_project: str = Field(default="FraudGuard-AI", alias="LANGSMITH_PROJECT")
    chroma_host: Optional[str] = Field(default=None, alias="CHROMA_HOST")
    chroma_port: Optional[int] = Field(default=None, alias="CHROMA_PORT")
    clerk_secret_key: Optional[str] = Field(default=None, alias="CLERK_SECRET_KEY")
    frontend_origin: str = Field(default="http://localhost:3000", alias="FRONTEND_ORIGIN")
    next_public_api_base_url: str = Field(
        default="http://localhost:8000",
        alias="NEXT_PUBLIC_API_BASE_URL",
    )

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        populate_by_name=True,
    )

    @field_validator("langsmith_endpoint", mode="before")
    @classmethod
    def normalize_langsmith_endpoint(cls, value: object) -> object:
        if not isinstance(value, str) or not value.strip():
            return "https://api.smith.langchain.com"
        endpoint = value.strip().rstrip("/")
        if endpoint.endswith("smith.langchain.com") and "api.smith.langchain.com" not in endpoint:
            return endpoint.replace("://smith.langchain.com", "://api.smith.langchain.com")
        return endpoint

    @field_validator("frontend_origin")
    @classmethod
    def strip_trailing_slash(cls, value: str) -> str:
        return value.rstrip("/")

    @field_validator("chroma_port", mode="before")
    @classmethod
    def blank_chroma_port_to_none(cls, value: object) -> object:
        if value == "":
            return None
        return value

    @field_validator("next_public_api_base_url", mode="before")
    @classmethod
    def blank_api_base_url_to_default(cls, value: object) -> object:
        if value == "":
            return "http://localhost:8000"
        return value

    @property
    def cors_origins(self) -> list[str]:
        origins = {self.frontend_origin, "http://localhost:3000", "http://127.0.0.1:3000"}
        return sorted(origins)

    @property
    def chroma_configured(self) -> bool:
        return bool(self.chroma_host and self.chroma_port)

    @property
    def openai_configured(self) -> bool:
        return bool(self.openai_api_key)

    @property
    def database_configured(self) -> bool:
        return bool(self.database_url)

    @property
    def langsmith_configured(self) -> bool:
        return bool(self.langsmith_api_key and self.langsmith_tracing.lower() == "true")


@lru_cache
def get_settings() -> Settings:
    return Settings()
