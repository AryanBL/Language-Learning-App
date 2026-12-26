"""Recorded HTTP exchanges with cookie handling and secret redaction."""

from __future__ import annotations

import http.cookiejar
import json
import re
import socket
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from typing import Any, Callable

from .records import RunDirectory, utc_now


_SENSITIVE_KEY = re.compile(
    r"(?i)(password|passwd|token|cookie|authorization|api[-_]?key|secret|credential)"
)
_BEARER = re.compile(r"(?i)\bbearer\s+[^\s\"',}]+")
_SAFE_REQUEST_HEADERS = ("Accept", "Content-Type", "Origin", "X-Request-ID")
_SAFE_RESPONSE_HEADERS = (
    "content-type",
    "retry-after",
    "x-request-id",
    "location",
    "cache-control",
)


def sanitize(value: Any, secrets: tuple[str, ...] = ()) -> Any:
    if isinstance(value, dict):
        return {
            str(key): "[redacted]"
            if _SENSITIVE_KEY.search(str(key))
            else sanitize(item, secrets)
            for key, item in value.items()
        }
    if isinstance(value, list | tuple):
        return [sanitize(item, secrets) for item in value]
    if isinstance(value, str):
        result = _BEARER.sub("Bearer [redacted]", value)
        for secret in secrets:
            if secret:
                result = result.replace(secret, "[redacted]")
        return result
    return value


@dataclass
class HttpResponse:
    status: int
    headers: dict[str, str]
    body: Any
    text: str

    def header(self, name: str, default: str | None = None) -> str | None:
        return self.headers.get(name.lower(), default)

    def require(self, *statuses: int) -> "HttpResponse":
        if self.status not in statuses:
            description = (
                self.body if isinstance(self.body, dict | list) else self.text[:500]
            )
            raise ApiFailure(self.status, description)
        return self


class ApiFailure(RuntimeError):
    def __init__(self, status: int, body: Any):
        self.status = status
        self.body = body
        super().__init__(f"HTTP {status}: {body}")


class HttpClient:
    """Small standard-library client. It never retries on its own."""

    def __init__(
        self,
        base_url: str,
        run: RunDirectory,
        *,
        service: str,
        timeout: float = 30,
        record: bool = True,
        default_headers: dict[str, str] | None = None,
    ):
        self.base_url = base_url.rstrip("/")
        self.run = run
        self.service = service
        self.timeout = timeout
        self.record = record
        self.default_headers = dict(default_headers or {})
        self.cookies = http.cookiejar.CookieJar()
        self.opener = urllib.request.build_opener(
            urllib.request.HTTPCookieProcessor(self.cookies)
        )

    def request(
        self,
        method: str,
        path: str,
        *,
        body: Any = None,
        headers: dict[str, str] | None = None,
        timeout: float | None = None,
        record_redactions: tuple[str, ...] = (),
        log_transform: Callable[[Any], Any] | None = None,
    ) -> HttpResponse:
        url = self.base_url + ("/" + path.lstrip("/") if path else "")
        request_headers = {
            "Accept": "application/json",
            "Accept-Encoding": "identity",
            **self.default_headers,
        }
        data = None
        if body is not None:
            data = json.dumps(body, ensure_ascii=False).encode("utf-8")
            request_headers["Content-Type"] = "application/json"
        for key, value in (headers or {}).items():
            request_headers[key] = value
        request = urllib.request.Request(
            url, data=data, headers=request_headers, method=method.upper()
        )
        started = time.monotonic()
        at = utc_now()
        status: int | None = None
        response_headers: dict[str, str] = {}
        raw = b""
        error: str | None = None
        try:
            with self.opener.open(request, timeout=timeout or self.timeout) as response:
                status = response.status
                response_headers = {
                    key.lower(): value for key, value in response.headers.items()
                }
                raw = response.read()
        except urllib.error.HTTPError as exc:
            status = exc.code
            response_headers = {
                key.lower(): value for key, value in exc.headers.items()
            }
            raw = exc.read()
        except (urllib.error.URLError, socket.timeout, TimeoutError, OSError) as exc:
            error = f"{type(exc).__name__}: {getattr(exc, 'reason', exc)}"
        elapsed_ms = round((time.monotonic() - started) * 1000)
        text = raw.decode("utf-8", errors="replace")
        parsed: Any = text
        if text:
            try:
                parsed = json.loads(text)
            except json.JSONDecodeError:
                parsed = text
        if status is None:
            self._record(
                at,
                method,
                path,
                body,
                request_headers,
                status,
                response_headers,
                None,
                text,
                elapsed_ms,
                error,
                record_redactions,
                log_transform,
            )
            raise ApiFailure(0, error or "Network request failed")
        response = HttpResponse(status, response_headers, parsed, text)
        self._record(
            at,
            method,
            path,
            body,
            request_headers,
            status,
            response_headers,
            parsed,
            text,
            elapsed_ms,
            error,
            record_redactions,
            log_transform,
        )
        return response

    def _record(
        self,
        at: str,
        method: str,
        path: str,
        request_body: Any,
        request_headers: dict[str, str],
        status: int | None,
        response_headers: dict[str, str],
        parsed: Any,
        text: str,
        elapsed_ms: int,
        error: str | None,
        redactions: tuple[str, ...],
        transform: Callable[[Any], Any] | None,
    ) -> None:
        if not self.record:
            return
        safe_response = parsed if parsed is not None else text
        if transform is not None:
            safe_response = transform(safe_response)
        self.run.append_jsonl(
            "http/exchanges.jsonl",
            {
                "at": at,
                "service": self.service,
                "method": method.upper(),
                "path": path,
                "url": self.base_url + "/" + path.lstrip("/"),
                "request_headers": {
                    key: value
                    for key, value in request_headers.items()
                    if key in _SAFE_REQUEST_HEADERS
                },
                "request_body": sanitize(request_body, redactions),
                "status": status,
                "response_headers": {
                    key: value
                    for key, value in response_headers.items()
                    if key in _SAFE_RESPONSE_HEADERS
                },
                "response_body": sanitize(safe_response, redactions),
                "duration_ms": elapsed_ms,
                "error": error,
            },
        )
