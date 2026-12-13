from functools import lru_cache
from pathlib import Path
from typing import Annotated, Literal

from pydantic import BeforeValidator, Field, SecretStr, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

PROVIDERS = Literal[
    "openai", "deepseek", "qwen", "zai", "moonshot", "openrouter", "custom", "fixture"
]
OUTPUT_MODES = Literal[
    "auto", "strict_json_schema", "json_schema", "json_object", "function", "prompt_json"
]
Seconds = Annotated[float, Field(gt=0, le=1800)]
NonnegativeInt = Annotated[int, Field(ge=0)]
PositiveInt = Annotated[int, Field(gt=0)]
ROOT_ENV = Path(__file__).resolve().parents[2] / ".env"


def inherit_blank(value):
    return None if isinstance(value, str) and not value.strip() else value


OptionalSeconds = Annotated[Seconds | None, BeforeValidator(inherit_blank)]
OptionalInt = Annotated[PositiveInt | None, BeforeValidator(inherit_blank)]
OptionalTopK = Annotated[NonnegativeInt | None, BeforeValidator(inherit_blank)]
OptionalFloat = Annotated[float | None, BeforeValidator(inherit_blank)]
OptionalBool = Annotated[bool | None, BeforeValidator(inherit_blank)]
OptionalAudioProvider = Annotated[
    Literal["openai", "fixture"] | None, BeforeValidator(inherit_blank)
]
OptionalProvider = Annotated[PROVIDERS | None, BeforeValidator(inherit_blank)]
OptionalOutputMode = Annotated[OUTPUT_MODES | None, BeforeValidator(inherit_blank)]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=ROOT_ENV, extra="ignore", hide_input_in_errors=True)

    database_url: str = "postgresql://language:language_dev_only@localhost:5432/language"

    @property
    def dsn(self) -> str:
        return self.database_url.replace("postgresql+psycopg://", "postgresql://", 1)

    app_environment: Literal["development", "test", "production"] = "production"
    ai_provider: PROVIDERS = "openai"
    ai_default_provider: OptionalProvider = None
    ai_default_model: str = ""
    ai_credentials: dict[PROVIDERS, dict[str, SecretStr]] = Field(default_factory=dict, repr=False)
    ai_model_profiles: dict[str, str] = Field(default_factory=dict)
    ai_pricing: dict[str, dict[str, float]] = Field(default_factory=dict)
    ai_log_usage: bool = True
    ai_log_cost: bool = True
    ai_log_request_metadata: bool = True
    openai_api_key: SecretStr | None = None
    openai_base_url: str = ""
    openai_model: str = ""
    deepseek_api_key: SecretStr | None = None
    deepseek_base_url: str = ""
    deepseek_model: str = ""
    qwen_api_key: SecretStr | None = None
    qwen_base_url: str = ""
    qwen_model: str = ""
    zai_api_key: SecretStr | None = None
    zai_base_url: str = ""
    zai_model: str = ""
    moonshot_api_key: SecretStr | None = None
    moonshot_base_url: str = ""
    moonshot_model: str = ""
    openrouter_api_key: SecretStr | None = None
    openrouter_base_url: str = ""
    openrouter_model: str = ""
    custom_api_key: SecretStr | None = None
    custom_base_url: str = ""
    custom_model: str = ""
    custom_max_tokens_field: Literal["max_tokens", "max_completion_tokens"] = "max_tokens"

    reading_diagnostic_v2_enabled: bool = False

    reading_generation_provider: OptionalProvider = None
    reading_generation_model: str = ""
    reading_generation_credential_alias: str = ""
    reading_generation_temperature: OptionalFloat = None
    reading_generation_top_p: OptionalFloat = None
    reading_generation_top_k: OptionalTopK = None
    reading_generation_frequency_penalty: OptionalFloat = None
    reading_generation_presence_penalty: OptionalFloat = None
    reading_generation_thinking: OptionalBool = None
    reading_generation_reasoning_effort: str = ""
    reading_generation_thinking_budget: OptionalInt = None
    reading_generation_max_completion_tokens: OptionalInt = None
    reading_generation_timeout_seconds: OptionalSeconds = None
    reading_generation_deadline_seconds: OptionalSeconds = None
    reading_generation_output_mode: OptionalOutputMode = None

    reading_review_provider: OptionalProvider = None
    reading_review_model: str = ""
    reading_review_credential_alias: str = ""
    reading_review_temperature: OptionalFloat = None
    reading_review_top_p: OptionalFloat = None
    reading_review_top_k: OptionalTopK = None
    reading_review_frequency_penalty: OptionalFloat = None
    reading_review_presence_penalty: OptionalFloat = None
    reading_review_thinking: OptionalBool = None
    reading_review_reasoning_effort: str = ""
    reading_review_thinking_budget: OptionalInt = None
    reading_review_max_completion_tokens: OptionalInt = None
    reading_review_timeout_seconds: OptionalSeconds = None
    reading_review_deadline_seconds: OptionalSeconds = None
    reading_review_output_mode: OptionalOutputMode = None

    reading_refinement_provider: OptionalProvider = None
    reading_refinement_model: str = ""
    reading_refinement_credential_alias: str = ""
    reading_refinement_temperature: OptionalFloat = None
    reading_refinement_top_p: OptionalFloat = None
    reading_refinement_top_k: OptionalTopK = None
    reading_refinement_frequency_penalty: OptionalFloat = None
    reading_refinement_presence_penalty: OptionalFloat = None
    reading_refinement_thinking: OptionalBool = None
    reading_refinement_reasoning_effort: str = ""
    reading_refinement_thinking_budget: OptionalInt = None
    reading_refinement_max_completion_tokens: OptionalInt = None
    reading_refinement_timeout_seconds: OptionalSeconds = None
    reading_refinement_deadline_seconds: OptionalSeconds = None
    reading_refinement_output_mode: OptionalOutputMode = None

    reading_call_timeout_seconds: int = Field(default=30, ge=1, le=120)
    reading_generation_attempts: int = Field(default=3, ge=1, le=3)
    reading_max_calls_per_module: int = Field(default=6, ge=2, le=6)
    reading_max_completion_tokens: int = Field(default=9000, ge=1000, le=20000)
    audio_provider: OptionalAudioProvider = None
    openai_audio_api_key: SecretStr | None = None
    openai_audio_model: str = "gpt-realtime-2.1-mini"
    openai_audio_voice: str = "marin"
    audio_directory: Path = Path("private-audio")
    fixture_speech_command: str = "espeak-ng"

    @model_validator(mode="after")
    def fixture_scope(self):
        if self.app_environment == "production" and "fixture" in (
            self.ai_provider,
            self.audio_provider,
            self.ai_default_provider,
            self.reading_generation_provider,
            self.reading_review_provider,
            self.reading_refinement_provider,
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
