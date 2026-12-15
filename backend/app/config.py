from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic import Field, SecretStr, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

ROOT_ENV = Path(__file__).resolve().parents[2] / ".env"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=ROOT_ENV, extra="ignore", env_ignore_empty=True, hide_input_in_errors=True
    )

    database_url: str = "postgresql://language:language_dev_only@localhost:5432/language"

    @property
    def dsn(self) -> str:
        return self.database_url.replace("postgresql+psycopg://", "postgresql://", 1)

    app_environment: Literal["development", "test", "production"] = "production"
    ai_provider: str = "openai"
    ai_default_provider: str = ""
    ai_default_model: str = ""
    ai_credentials: SecretStr = SecretStr("")
    ai_model_profiles: SecretStr = SecretStr("")
    ai_pricing: SecretStr = SecretStr("")
    ai_log_usage: bool = True
    ai_log_cost: bool = True
    ai_log_request_metadata: bool = True
    ai_log_full_prompts: bool = False
    ai_log_full_responses: bool = False

    openai_base_url: str = "https://api.openai.com/v1"
    deepseek_base_url: str = "https://api.deepseek.com"
    qwen_base_url: str = ""
    zai_base_url: str = "https://api.z.ai/api/paas/v4"
    moonshot_base_url: str = "https://api.moonshot.ai/v1"
    openrouter_base_url: str = "https://openrouter.ai/api/v1"
    custom_base_url: str = ""

    deepseek_api_key: SecretStr | None = None
    qwen_api_key: SecretStr | None = None
    zai_api_key: SecretStr | None = None
    moonshot_api_key: SecretStr | None = None
    openrouter_api_key: SecretStr | None = None
    custom_api_key: SecretStr | None = None

    deepseek_model: str = ""
    qwen_model: str = ""
    zai_model: str = ""
    moonshot_model: str = ""
    openrouter_model: str = ""
    custom_model: str = ""
    custom_max_tokens_field: Literal["max_tokens", "max_completion_tokens"] = "max_tokens"
    openrouter_zdr: bool = False
    openai_model: str = ""
    writing_diagnostic_v2_enabled: bool = False
    writing_replenish_on_demand: bool = False
    writing_v2_review_model: str = ""
    writing_v2_second_model: str = ""
    writing_max_completion_tokens: int = Field(default=7200, gt=0)
    writing_call_timeout_seconds: float = Field(default=120, gt=0, le=600)
    writing_call_deadline_seconds: float = Field(default=120, gt=0, le=600)
    writing_max_attempts_per_operation: int = Field(default=2, ge=1, le=3)
    openai_api_key: SecretStr | None = None
    audio_provider: Literal["", "openai", "fixture"] = ""
    openai_audio_api_key: SecretStr | None = None
    openai_audio_model: str = "gpt-realtime-2.1-mini"
    openai_audio_voice: str = "marin"
    audio_directory: Path = Path("private-audio")
    fixture_speech_command: str = "espeak-ng"

    @model_validator(mode="after")
    def fixture_scope(self):
        from app.assessment.text_ai.capabilities import PROVIDERS

        for name in (self.ai_provider, self.ai_default_provider):
            if name and name not in PROVIDERS:
                raise ValueError("Unknown global text AI provider")
        if self.app_environment == "production" and "fixture" in (
            self.ai_provider,
            self.ai_default_provider,
            self.audio_provider,
        ):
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
