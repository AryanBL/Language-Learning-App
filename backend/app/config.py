from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic import SecretStr, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file="../.env", extra="ignore")

    database_url: str = "postgresql://language:language_dev_only@localhost:5432/language"

    @property
    def dsn(self) -> str:
        return self.database_url.replace("postgresql+psycopg://", "postgresql://", 1)

    app_environment: Literal["development", "test", "production"] = "production"
    ai_provider: Literal["openai", "fixture"] = "openai"
    openai_model: str = ""
    writing_diagnostic_v2_enabled: bool = False
    writing_v2_review_model: str = ""
    writing_v2_second_model: str = ""
    openai_api_key: SecretStr | None = None
    openai_audio_model: str = "gpt-realtime-2.1-mini"
    openai_audio_voice: str = "marin"
    audio_directory: Path = Path("private-audio")
    fixture_speech_command: str = "espeak-ng"

    @model_validator(mode="after")
    def fixture_scope(self):
        if self.ai_provider == "fixture" and self.app_environment == "production":
            raise ValueError("Fixtures require a development or test environment")
        return self

    frontend_origin: str = "http://localhost:3000"
    cookie_secure: bool = False
    session_hours: int = 24
    verify_hours: int = 2
    smtp_host: str = "localhost"
    smtp_port: int = 1025
    email_from: str = "verify@language.local"


@lru_cache
def get_settings() -> Settings:
    return Settings()
