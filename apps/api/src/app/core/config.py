from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_prefix="STUDY_TOOL_",
        extra="ignore",
    )

    app_name: str = "StudyFoundry API"
    api_prefix: str = "/api/v1"
    database_url: str = "postgresql+psycopg://study_tool:study_tool@localhost:5432/study_tool"
    uploads_dir: Path = Field(default=Path("apps/api/data/uploads"))
    ai_provider: str = "stub"
    openai_api_key: str | None = None
    frontend_url: str = "http://localhost:3000"


@lru_cache
def get_settings() -> Settings:
    return Settings()

