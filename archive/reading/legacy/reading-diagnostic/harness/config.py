"""Configuration loaded from the repository environment without importing the backend."""

from __future__ import annotations

import json
import os
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit


ROOT = Path(__file__).resolve().parents[2]


class ConfigurationError(RuntimeError):
    pass


def read_dotenv(path: Path) -> dict[str, str]:
    values: dict[str, str] = {}
    if not path.is_file():
        return values
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        if line.startswith("export "):
            line = line[7:].lstrip()
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
            value = value[1:-1]
        if key.replace("_", "").isalnum():
            values[key] = value
    return values


def environment(root: Path = ROOT) -> dict[str, str]:
    """Process values win, matching how Compose receives overrides."""
    return {**read_dotenv(root / ".env"), **os.environ}


def _integer(
    env: dict[str, str], name: str, default: int, *, low: int, high: int
) -> int:
    raw = env.get(name, "").strip()
    if not raw:
        return default
    try:
        value = int(raw)
    except ValueError as exc:
        raise ConfigurationError(f"{name} must be an integer") from exc
    if not low <= value <= high:
        raise ConfigurationError(f"{name} must be between {low} and {high}")
    return value


@dataclass(frozen=True)
class SolverSettings:
    base_url: str
    model: str = field(repr=False)
    api_key: str | None = field(default=None, repr=False)
    timeout_seconds: int = 120
    max_attempts: int = 3
    temperature: float | None = None
    max_tokens: int | None = None
    reasoning_disabled: bool = False

    @property
    def endpoint(self) -> str:
        parsed = urlsplit(self.base_url)
        path = parsed.path.rstrip("/")
        if not path.endswith("/chat/completions"):
            path += "/chat/completions"
        return urlunsplit((parsed.scheme, parsed.netloc, path, "", ""))


@dataclass(frozen=True)
class Settings:
    root: Path
    runs_root: Path
    env: dict[str, str]
    solver: SolverSettings
    content_wait_seconds: int
    evaluation_wait_seconds: int
    report_wait_seconds: int


def load_settings(root: Path = ROOT) -> Settings:
    env = environment(root)
    base_url = env.get("READING_SOLVER_BASE_URL", "").strip()
    model = env.get("READING_SOLVER_MODEL", "").strip()
    api_key = env.get("READING_SOLVER_API_KEY", "").strip()
    provider = env.get("READING_SOLVER_PROVIDER", "").strip()
    if provider:
        alias = env.get("READING_SOLVER_CREDENTIAL_ALIAS", "").strip()
        try:
            route = json.loads(env.get("AI_CUSTOM_PROVIDERS") or "{}")[provider]
            credentials = json.loads(env.get("AI_CREDENTIALS") or "{}")
            base_url = base_url or route["base_url"].strip()
            model = model or route["model"].strip()
            api_key = api_key or credentials.get(provider, {}).get(alias, "").strip()
        except (ValueError, KeyError, TypeError, AttributeError):
            raise ConfigurationError("Invalid named solver provider configuration") from None
        if alias and not api_key:
            raise ConfigurationError("Missing credential for the named solver provider")
    # With no dedicated answerer settings, reuse the already configured default
    # text model. This keeps the harness to one command for an existing setup.
    if not model:
        model = env.get("AI_DEFAULT_MODEL", "").strip()
    default_provider = (
        (env.get("AI_DEFAULT_PROVIDER") or env.get("AI_PROVIDER") or "").strip().lower()
    )
    if not base_url and default_provider == "custom":
        base_url = env.get("CUSTOM_BASE_URL", "").strip()
        api_key = api_key or env.get("CUSTOM_API_KEY", "").strip()
    elif not base_url and default_provider == "openrouter":
        base_url = env.get(
            "OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1"
        ).strip()
        api_key = api_key or env.get("OPENROUTER_API_KEY", "").strip()
    missing = [
        name
        for name, value in (
            ("READING_SOLVER_BASE_URL", base_url),
            ("READING_SOLVER_MODEL", model),
        )
        if not value
    ]
    if missing:
        raise ConfigurationError(
            "The answerer is not configured. Set an OpenAI-compatible endpoint explicitly "
            "with READING_SOLVER_BASE_URL and READING_SOLVER_MODEL, or configure "
            "AI_DEFAULT_PROVIDER=custom (CUSTOM_BASE_URL) or openrouter with AI_DEFAULT_MODEL. "
            "Missing: " + ", ".join(missing)
        )
    parsed = urlsplit(base_url)
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        raise ConfigurationError("READING_SOLVER_BASE_URL must be an http(s) URL")
    if parsed.username or parsed.password:
        raise ConfigurationError(
            "Put solver credentials in READING_SOLVER_API_KEY, not the URL"
        )

    providers = {
        key: env.get(key, "").strip().lower()
        for key in (
            "READING_GENERATION_PROVIDER",
            "READING_REFINEMENT_PROVIDER",
            "READING_REVIEW_PROVIDER",
            "READING_REPORT_PROVIDER",
            "AI_DEFAULT_PROVIDER",
        )
    }
    if any(value == "fixture" for value in providers.values()):
        raise ConfigurationError(
            "This harness requires real model providers; fixture generation/answering "
            "does not satisfy LLM-generated passages. Remove fixture provider settings from .env."
        )

    temperature_raw = env.get("READING_SOLVER_TEMPERATURE", "").strip()
    try:
        temperature = float(temperature_raw) if temperature_raw else None
    except ValueError as exc:
        raise ConfigurationError("READING_SOLVER_TEMPERATURE must be a number") from exc
    max_tokens = (
        _integer(env, "READING_SOLVER_MAX_TOKENS", 0, low=0, high=200_000) or None
    )

    solver = SolverSettings(
        base_url=base_url,
        model=model,
        api_key=api_key or None,
        timeout_seconds=_integer(
            env, "READING_SOLVER_TIMEOUT_SECONDS", 120, low=5, high=3600
        ),
        max_attempts=_integer(env, "READING_SOLVER_MAX_ATTEMPTS", 3, low=1, high=10),
        temperature=temperature,
        max_tokens=max_tokens,
        reasoning_disabled=env.get("READING_SOLVER_REASONING_DISABLED", "").lower() == "true",
    )
    return Settings(
        root=root,
        runs_root=root / "reading-diagnostic" / "runs",
        env=env,
        solver=solver,
        content_wait_seconds=_integer(
            env, "READING_DIAGNOSTIC_WAIT_SECONDS", 1800, low=30, high=86_400
        ),
        evaluation_wait_seconds=_integer(
            env, "READING_DIAGNOSTIC_EVALUATION_SECONDS", 180, low=10, high=3600
        ),
        report_wait_seconds=_integer(
            env, "READING_DIAGNOSTIC_REPORT_SECONDS", 300, low=10, high=3600
        ),
    )
