import json
from functools import lru_cache
from pathlib import Path
from typing import Annotated, Literal, get_args

from pydantic import (
    BaseModel,
    BeforeValidator,
    ConfigDict,
    Field,
    FiniteFloat,
    JsonValue,
    SecretStr,
    StringConstraints,
    model_validator,
)
from pydantic_settings import BaseSettings, NoDecode, SettingsConfigDict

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
OptionalFloat = Annotated[FiniteFloat | None, BeforeValidator(inherit_blank)]
OptionalBool = Annotated[bool | None, BeforeValidator(inherit_blank)]
OptionalAudioProvider = Annotated[
    Literal["openai", "fixture"] | None, BeforeValidator(inherit_blank)
]
ProviderName = Annotated[
    str, StringConstraints(strip_whitespace=True, pattern=r"^[a-z][a-z0-9_-]*$")
]
OptionalProvider = Annotated[ProviderName | None, BeforeValidator(inherit_blank)]
OptionalOutputMode = Annotated[OUTPUT_MODES | None, BeforeValidator(inherit_blank)]


def parse_parameters(value):
    if isinstance(value, str):
        return json.loads(value) if value.strip() else {}
    return value


RequestParameters = Annotated[dict[str, JsonValue], NoDecode, BeforeValidator(parse_parameters)]
TokenField = Literal["max_tokens", "max_completion_tokens"]


class CustomProvider(BaseModel):
    model_config = ConfigDict(extra="forbid", hide_input_in_errors=True)

    base_url: str
    model: str = ""
    api_key: SecretStr | None = Field(default=None, repr=False)
    adapter: ProviderName = "custom"
    max_tokens_field: TokenField | None = None


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=ROOT_ENV, env_ignore_empty=True, extra="ignore", hide_input_in_errors=True
    )

    database_url: str = "postgresql://language:language_dev_only@localhost:5432/language"

    @property
    def dsn(self) -> str:
        return self.database_url.replace("postgresql+psycopg://", "postgresql://", 1)

    app_environment: Literal["development", "test", "production"] = "production"
    communication_trace: bool = False
    ai_provider: ProviderName = "openai"
    ai_default_provider: OptionalProvider = None
    ai_default_model: str = ""
    diagnostic_fallback_model: str = ""
    ai_output_mode: OptionalOutputMode = None
    ai_request_parameters: RequestParameters = Field(default_factory=dict, repr=False)
    ai_custom_providers: dict[ProviderName, CustomProvider] = Field(
        default_factory=dict, repr=False
    )
    ai_credentials: dict[ProviderName, dict[str, SecretStr]] = Field(
        default_factory=dict, repr=False
    )
    ai_model_profiles: dict[str, str | dict[str, JsonValue]] = Field(default_factory=dict)
    ai_pricing: dict[str, dict[str, float]] = Field(default_factory=dict)
    ai_log_usage: bool = True
    ai_log_cost: bool = True
    ai_log_request_metadata: bool = True
    diagnostic_llm_log: Literal["off", "metadata", "full"] = "off"
    diagnostic_llm_log_dir: str = "logs/diagnostics"
    diagnostic_llm_log_bytes: int = Field(default=25_000_000, ge=1024)
    diagnostic_llm_log_backups: int = Field(default=4, ge=1, le=50)
    openai_api_key: SecretStr | None = None
    openai_model: str = ""
    deepseek_api_key: SecretStr | None = None
    deepseek_model: str = ""
    qwen_api_key: SecretStr | None = None
    qwen_model: str = ""
    zai_api_key: SecretStr | None = None
    zai_model: str = ""
    moonshot_api_key: SecretStr | None = None
    moonshot_model: str = ""
    openrouter_api_key: SecretStr | None = None
    openrouter_model: str = ""
    custom_api_key: SecretStr | None = None
    custom_base_url: str = ""
    custom_model: str = ""
    custom_max_tokens_field: TokenField = "max_tokens"

    ai_log_full_prompts: bool = False
    ai_log_full_responses: bool = False
    openai_base_url: str = "https://api.openai.com/v1"
    deepseek_base_url: str = "https://api.deepseek.com"
    qwen_base_url: str = ""
    zai_base_url: str = "https://api.z.ai/api/paas/v4"
    moonshot_base_url: str = "https://api.moonshot.ai/v1"
    openrouter_base_url: str = "https://openrouter.ai/api/v1"
    openrouter_zdr: bool = False
    writing_diagnostic_v2_enabled: bool = False
    writing_replenish_on_demand: bool = False
    writing_v2_review_model: str = ""
    writing_v2_second_model: str = ""
    writing_max_completion_tokens: int = Field(default=7200, gt=0)
    writing_call_timeout_seconds: float = Field(default=120, gt=0, le=600)
    writing_call_deadline_seconds: float = Field(default=120, gt=0, le=600)
    writing_max_attempts_per_operation: int = Field(default=2, ge=1, le=3)

    reading_timed_skill: str = "2.6.0"
    reading_worker_language: Literal["en"] = "en"
    reading_worker_poll_seconds: float = Field(default=2, ge=0.25, le=60)
    reading_generation_concurrency: int = Field(default=2, ge=1, le=8)
    reading_candidate_attempts: int = Field(default=4, ge=1, le=4)
    reading_passage_attempts: int = Field(default=3, ge=1)
    reading_suitability_attempts: int = Field(default=3, ge=1)
    reading_opportunity_discovery_attempts: int = Field(default=3, ge=1)
    reading_opportunity_review_attempts: int = Field(default=3, ge=1)
    reading_question_attempts: int = Field(default=3, ge=1)
    reading_length_repairs: int = Field(default=2, ge=0, le=2)
    reading_transport_retries: int = Field(default=2, ge=0, le=2)
    reading_question_refinements: int = Field(default=6, ge=0, le=10)
    reading_independent_review_attempts: int = Field(default=3, ge=1, le=3)
    reading_bypass_blind_review: bool = False
    reading_passage_model: str = ""
    reading_passage_repair_model: str = ""
    reading_questions_model: str = ""
    reading_passage_max_completion_tokens: PositiveInt = 3500
    reading_questions_max_completion_tokens: PositiveInt = 8000
    reading_suitability_max_completion_tokens: PositiveInt = 16000
    reading_opportunity_discovery_max_completion_tokens: PositiveInt = 12000
    reading_opportunity_review_max_completion_tokens: PositiveInt = 14000
    reading_waiting_only: bool = True
    reading_stock_per_band: int = Field(default=3, ge=0, le=50)
    reading_custom_spacing_seconds: float | None = Field(default=None, ge=0, le=120)
    reading_custom_retry_base_seconds: float = Field(default=15, ge=0, le=60)
    reading_rejection_backoff_seconds: float = Field(default=5, ge=0, le=300)
    reading_similarity_enabled: bool = False
    reading_expiration_interval: float = Field(default=2, ge=0.25, le=60)

    reading_report_provider: OptionalProvider = "openrouter"
    reading_report_model: str = "nvidia/nemotron-3.5-super-vl:free"
    reading_report_credential_alias: str = ""
    reading_report_temperature: OptionalFloat = None
    reading_report_top_p: OptionalFloat = None
    reading_report_top_k: OptionalTopK = None
    reading_report_frequency_penalty: OptionalFloat = None
    reading_report_presence_penalty: OptionalFloat = None
    reading_report_thinking: OptionalBool = None
    reading_report_reasoning_effort: str = ""
    reading_report_thinking_budget: OptionalInt = None
    reading_report_max_completion_tokens: OptionalInt = 4096
    reading_report_timeout_seconds: OptionalSeconds = 120
    reading_report_deadline_seconds: OptionalSeconds = None
    reading_report_output_mode: OptionalOutputMode = "strict_json_schema"
    reading_report_request_parameters: RequestParameters = Field(
        default_factory=dict, repr=False
    )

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
    reading_generation_request_parameters: RequestParameters = Field(
        default_factory=dict, repr=False
    )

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
    reading_review_max_completion_tokens: OptionalInt = 24000
    reading_review_timeout_seconds: OptionalSeconds = None
    reading_review_deadline_seconds: OptionalSeconds = None
    reading_review_output_mode: OptionalOutputMode = None
    reading_review_request_parameters: RequestParameters = Field(default_factory=dict, repr=False)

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
    reading_refinement_request_parameters: RequestParameters = Field(
        default_factory=dict, repr=False
    )

    reading_call_timeout_seconds: Seconds = 30
    # A module that spends a retry on passage, suitability and opportunity review
    # needs ten operations to reach its first blind review, and three more to
    # refine, re-check the answers and solve blindly again.
    reading_max_calls_per_module: int = Field(default=32, ge=2)
    reading_max_http_attempts: int | None = Field(default=48, ge=2)
    reading_attempt_log_directory: str = "artifacts/reading-attempts"
    reading_provider_failure_threshold: int = Field(default=2, ge=1, le=10)
    reading_provider_cooldown_seconds: int = Field(default=60, ge=1, le=3600)
    reading_provider_configuration_cooldown_seconds: int = Field(default=900, ge=60, le=86400)
    reading_module_deadline_seconds: Seconds = 900
    reading_recovery_max_attempts: int = Field(default=3, ge=1, le=10)
    reading_free_spacing_seconds: float = Field(default=15, ge=0, le=120)
    reading_max_completion_tokens: PositiveInt = 9000
    audio_provider: OptionalAudioProvider = None
    openai_audio_api_key: SecretStr | None = None
    openai_audio_model: str = "gpt-realtime-2.1-mini"
    openai_audio_voice: str = "marin"
    audio_directory: Path = Path("private-audio")
    fixture_speech_command: str = "espeak-ng"

    @model_validator(mode="after")
    def custom_provider_names(self):
        if self.ai_custom_providers.keys() & set(get_args(PROVIDERS)):
            raise ValueError("Custom provider names must differ from built-in provider names")
        return self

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
