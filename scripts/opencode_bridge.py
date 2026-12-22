"""Local OpenAI-compatible bridge to OpenCode's session API.

The backend needs one OpenAI-compatible Chat Completions endpoint per stage.
OpenCode exposes its free models only through the OpenCode server session API,
so this small local bridge translates one Chat Completions request into one
isolated, tool-disabled OpenCode session and returns the assistant text.

Run on the host or with Docker host networking so it can reach the OpenCode
background service on 127.0.0.1. Credentials are read from OpenCode's state
file and are never logged.
"""

from __future__ import annotations

import argparse
import base64
import json
import logging
import os
import time
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

LOG = logging.getLogger("opencode_bridge")
DEFAULT_STATE_FILE = "~/.local/state/opencode/service.json"
MAX_BODY_BYTES = 16 * 1024 * 1024
POLL_INTERVAL_SECONDS = 0.5
_NO_PROXY = urllib.request.build_opener(urllib.request.ProxyHandler({}))


class BridgeError(Exception):
    def __init__(
        self,
        status: int,
        code: str,
        message: str,
        *,
        retry_after: float | None = None,
    ) -> None:
        super().__init__(message)
        self.status = status
        self.code = code
        self.message = message
        self.retry_after = retry_after


class OpenCodeError(Exception):
    def __init__(
        self,
        status: int,
        code: str,
        message: str,
        *,
        retry_after: float | None = None,
        error_type: str | None = None,
    ) -> None:
        super().__init__(message)
        self.status = status
        self.code = code
        self.message = message
        self.retry_after = retry_after
        self.error_type = error_type


def _service_state(path: Path) -> tuple[str, str]:
    try:
        state = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise BridgeError(400, "configuration", "OpenCode service state file not found") from None
    except (OSError, ValueError):
        raise BridgeError(400, "configuration", "OpenCode service state file is unreadable") from None
    if not isinstance(state, dict):
        raise BridgeError(400, "configuration", "OpenCode service state file is invalid")
    url = state.get("url")
    password = state.get("password")
    if not isinstance(url, str) or not url.startswith(("http://", "https://")):
        raise BridgeError(400, "configuration", "OpenCode service URL is unavailable")
    if not isinstance(password, str) or not password:
        raise BridgeError(400, "configuration", "OpenCode service password is unavailable")
    return url.rstrip("/"), password


def _opencode_request(
    base_url: str,
    password: str,
    method: str,
    path: str,
    body: dict[str, Any] | None = None,
    *,
    timeout: float = 30.0,
) -> Any:
    data = json.dumps(body).encode("utf-8") if body is not None else None
    token = base64.b64encode(("opencode:" + password).encode("utf-8")).decode("ascii")
    request = urllib.request.Request(
        base_url + path,
        data=data,
        method=method,
        headers={
            "Authorization": "Basic " + token,
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
    )
    try:
        with _NO_PROXY.open(request, timeout=timeout) as response:
            raw = response.read()
            if not raw.strip():
                return None
            return json.loads(raw.decode("utf-8"))
    except urllib.error.HTTPError as exc:
        raw = exc.read(4096)
        error_type = None
        message = "OpenCode request failed"
        retry_after = None
        try:
            payload = json.loads(raw.decode("utf-8", errors="replace"))
        except ValueError:
            payload = {}
        if isinstance(payload, dict):
            error = payload.get("error")
            if isinstance(error, dict):
                value = error.get("type") or error.get("code")
                error_type = value if isinstance(value, str) else None
                text = error.get("message")
                if isinstance(text, str) and text:
                    message = text[:300]
            elif isinstance(error, str):
                error_type = error
            retry_ms = payload.get("retryAfterMs")
            if isinstance(retry_ms, (int, float)) and retry_ms >= 0:
                retry_after = retry_ms / 1000.0
        code = error_type or f"http_{exc.code}"
        raise OpenCodeError(
            exc.code,
            code,
            message,
            retry_after=retry_after,
            error_type=error_type,
        ) from None
    except (urllib.error.URLError, TimeoutError, OSError):
        raise OpenCodeError(503, "connection_error", "OpenCode server is unreachable") from None
    except (ValueError, UnicodeError):
        raise OpenCodeError(502, "invalid_response", "OpenCode returned invalid JSON") from None


def _prompt_text(body: dict[str, Any]) -> str:
    messages = body.get("messages")
    if not isinstance(messages, list) or not messages:
        raise BridgeError(400, "configuration", "messages must be a non-empty array")
    if body.get("tools"):
        raise BridgeError(400, "configuration", "tool calls are not supported by this bridge")
    sections: list[str] = []
    for message in messages:
        if not isinstance(message, dict):
            continue
        role = str(message.get("role") or "user").strip().lower() or "user"
        content = message.get("content")
        if isinstance(content, list):
            content = "\n".join(
                str(part.get("text") or "")
                for part in content
                if isinstance(part, dict) and part.get("type") == "text"
            )
        if not isinstance(content, str) or not content.strip():
            continue
        label = {"system": "System instructions", "developer": "System instructions"}.get(
            role, role.title()
        )
        sections.append(f"{label}:\n{content}")
    if not sections:
        raise BridgeError(400, "configuration", "messages contain no text")
    response_format = body.get("response_format")
    if isinstance(response_format, dict):
        kind = response_format.get("type")
        if kind == "json_schema":
            spec = response_format.get("json_schema")
            schema = spec.get("schema") if isinstance(spec, dict) else None
            if schema is not None:
                sections.append(
                    "Return only one JSON object conforming to this JSON Schema. "
                    "Do not wrap it in Markdown.\n"
                    + json.dumps(schema, ensure_ascii=False, separators=(",", ":"))
                )
        elif kind == "json_object":
            sections.append("Return only one JSON object and no Markdown.")
    sections.append("Reply with the final answer only. Do not use tools.")
    return "\n\n".join(sections)


def _assistant_result(messages: Any) -> dict[str, Any] | None:
    if not isinstance(messages, dict):
        return None
    data = messages.get("data")
    if not isinstance(data, list):
        return None
    for item in reversed(data):
        if isinstance(item, dict) and item.get("type") == "assistant":
            return item
    return None


def _session_error(messages: Any, info: dict[str, Any]) -> dict[str, Any] | None:
    assistant = _assistant_result(messages)
    if isinstance(assistant, dict) and isinstance(assistant.get("error"), dict):
        return assistant["error"]
    if isinstance(messages, dict):
        data = messages.get("data")
        if isinstance(data, list):
            for item in reversed(data):
                if (
                    isinstance(item, dict)
                    and item.get("type") == "idle"
                    and isinstance(item.get("error"), dict)
                ):
                    return item["error"]
    if isinstance(info.get("error"), dict):
        return info["error"]
    return None


def _raise_session_error(error: dict[str, Any]) -> None:
    failure_type = error.get("type")
    status = error.get("status")
    retry_ms = error.get("retryAfterMs")
    retry_after = (
        retry_ms / 1000.0
        if isinstance(retry_ms, (int, float)) and retry_ms >= 0
        else None
    )
    response = error.get("response")
    body = response.get("body") if isinstance(response, dict) else None
    source = f"{failure_type or ''} {body or ''}"
    if "FreeUsageLimitError" in source or failure_type == "provider.free-limit":
        raise OpenCodeError(
            429,
            "FreeUsageLimitError",
            "OpenCode free usage limit reached",
            retry_after=retry_after,
            error_type="FreeUsageLimitError",
        )
    if isinstance(status, int) and status in (429, 503):
        raise OpenCodeError(
            status,
            "rate_limit_exceeded" if status == 429 else "provider_unavailable",
            "OpenCode provider is unavailable",
            retry_after=retry_after,
        )
    if isinstance(status, int) and status in (401, 403):
        raise OpenCodeError(401, "invalid_api_key", "OpenCode credentials are invalid")
    if isinstance(status, int) and status in (400, 404, 422):
        raise OpenCodeError(400, "configuration", "OpenCode rejected the request")
    raise OpenCodeError(502, "provider_error", "OpenCode provider failed")


def _map_error(exc: OpenCodeError) -> BridgeError:
    if exc.code == "FreeUsageLimitError" or exc.error_type == "FreeUsageLimitError":
        return BridgeError(
            429,
            "FreeUsageLimitError",
            "OpenCode free usage limit reached",
            retry_after=exc.retry_after,
        )
    if exc.status in (401, 403):
        return BridgeError(401, "invalid_api_key", "OpenCode credentials are invalid")
    if exc.status == 429:
        return BridgeError(
            429,
            "rate_limit_exceeded",
            "OpenCode rate limit reached",
            retry_after=exc.retry_after,
        )
    if exc.status == 503:
        return BridgeError(503, "provider_unavailable", "OpenCode server is unavailable")
    if exc.status in (400, 404, 422):
        return BridgeError(400, "configuration", exc.message)
    return BridgeError(502, "provider_error", exc.message)


def _complete_chat(body: dict[str, Any], args: argparse.Namespace) -> dict[str, Any]:
    requested_model = body.get("model")
    if not isinstance(requested_model, str) or not requested_model.strip():
        requested_model = args.model
    model_id = requested_model.strip().removeprefix(args.provider + "/")
    if not model_id:
        raise BridgeError(400, "configuration", "model is required")
    prompt = _prompt_text(body)
    base_url, password = _service_state(Path(args.service_file).expanduser())

    session_body: dict[str, Any] = {
        "title": "reading-refinement",
        "agent": args.agent,
        "model": {"providerID": args.provider, "id": model_id},
        "location": {"directory": args.directory},
        "permissions": [{"action": "*", "resource": "*", "effect": "deny"}],
    }
    if args.variant:
        session_body["model"]["variant"] = args.variant

    session_id = None
    try:
        created = _opencode_request(
            base_url, password, "POST", "/api/session", session_body, timeout=30.0
        )
        session_id = created.get("data", {}).get("id") if isinstance(created, dict) else None
        if not isinstance(session_id, str) or not session_id:
            raise OpenCodeError(502, "invalid_response", "OpenCode did not create a session")
        _opencode_request(
            base_url,
            password,
            "POST",
            f"/api/session/{session_id}/prompt",
            {"text": prompt},
            timeout=30.0,
        )
        deadline = time.monotonic() + args.timeout
        info: dict[str, Any] = {}
        while time.monotonic() < deadline:
            response = _opencode_request(
                base_url,
                password,
                "GET",
                f"/api/session/{session_id}",
                timeout=15.0,
            )
            info = response.get("data", {}) if isinstance(response, dict) else {}
            if info.get("outcome") in {"succeeded", "failed", "interrupted"}:
                break
            time.sleep(POLL_INTERVAL_SECONDS)
        else:
            raise BridgeError(504, "timeout", "OpenCode session timed out")

        messages = _opencode_request(
            base_url,
            password,
            "GET",
            f"/api/session/{session_id}/message",
            timeout=15.0,
        )
        if info.get("outcome") != "succeeded":
            error = _session_error(messages, info)
            if error is not None:
                _raise_session_error(error)
            raise OpenCodeError(502, "provider_error", "OpenCode session did not succeed")

        assistant = _assistant_result(messages)
        if assistant is None:
            raise OpenCodeError(502, "invalid_response", "OpenCode returned no assistant message")
        if isinstance(assistant.get("error"), dict):
            _raise_session_error(assistant["error"])
        content_parts: list[str] = []
        for part in assistant.get("content", []):
            if isinstance(part, dict) and part.get("type") == "text":
                text = part.get("text")
                if isinstance(text, str):
                    content_parts.append(text)
        content = "".join(content_parts)
        if not content.strip():
            raise OpenCodeError(502, "invalid_response", "OpenCode returned no text")

        finish = assistant.get("finish")
        finish_reason = {
            "stop": "stop",
            "length": "length",
            "content-filter": "content_filter",
        }.get(finish, "stop")
        tokens = info.get("tokens") if isinstance(info.get("tokens"), dict) else {}
        input_tokens = tokens.get("input")
        output_tokens = tokens.get("output")
        reasoning_tokens = tokens.get("reasoning")
        usage: dict[str, Any] = {}
        if isinstance(input_tokens, int) and input_tokens >= 0:
            usage["prompt_tokens"] = input_tokens
        if isinstance(output_tokens, int) and output_tokens >= 0:
            usage["completion_tokens"] = output_tokens
        if "prompt_tokens" in usage or "completion_tokens" in usage:
            usage["total_tokens"] = usage.get("prompt_tokens", 0) + usage.get(
                "completion_tokens", 0
            )
        if isinstance(reasoning_tokens, int) and reasoning_tokens >= 0:
            usage["completion_tokens_details"] = {"reasoning_tokens": reasoning_tokens}
        return {
            "id": "chatcmpl-" + session_id,
            "object": "chat.completion",
            "created": int(time.time()),
            "model": model_id,
            "choices": [
                {
                    "index": 0,
                    "message": {"role": "assistant", "content": content},
                    "finish_reason": finish_reason,
                }
            ],
            "usage": usage,
        }
    except OpenCodeError as exc:
        raise _map_error(exc) from None
    finally:
        if session_id:
            try:
                _opencode_request(
                    base_url,
                    password,
                    "DELETE",
                    f"/api/session/{session_id}",
                    timeout=10.0,
                )
            except OpenCodeError:
                LOG.warning("Failed to delete OpenCode session %s", session_id)


class Handler(BaseHTTPRequestHandler):
    server_version = "OpenCodeBridge/1.0"

    def _json(self, status: int, payload: Any, headers: dict[str, str] | None = None) -> None:
        raw = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw)))
        for name, value in (headers or {}).items():
            self.send_header(name, value)
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self) -> None:  # noqa: N802
        if self.path.rstrip("/") in ("/health", "/health/ready", "/v1/health"):
            self._json(200, {"ok": True})
            return
        if self.path.rstrip("/") in ("/v1/models", "/models"):
            self._json(
                200,
                {
                    "object": "list",
                    "data": [
                        {
                            "id": self.server.args.model,
                            "object": "model",
                            "owned_by": "opencode",
                        }
                    ],
                },
            )
            return
        self._json(404, {"error": {"message": "Not found", "type": "invalid_request_error"}})

    def do_POST(self) -> None:  # noqa: N802
        if self.path.rstrip("/") not in ("/v1/chat/completions", "/chat/completions"):
            self._json(404, {"error": {"message": "Not found", "type": "invalid_request_error"}})
            return
        length = self.headers.get("Content-Length")
        try:
            size = int(length or "0")
        except ValueError:
            size = 0
        if size <= 0 or size > MAX_BODY_BYTES:
            self._json(
                400,
                {
                    "error": {
                        "message": "Invalid request body size",
                        "type": "invalid_request_error",
                        "code": "configuration",
                    }
                },
            )
            return
        try:
            body = json.loads(self.rfile.read(size).decode("utf-8"))
        except (ValueError, UnicodeError):
            self._json(
                400,
                {
                    "error": {
                        "message": "Invalid JSON body",
                        "type": "invalid_request_error",
                        "code": "invalid_json",
                    }
                },
            )
            return
        if not isinstance(body, dict):
            self._json(
                400,
                {
                    "error": {
                        "message": "Request body must be an object",
                        "type": "invalid_request_error",
                        "code": "configuration",
                    }
                },
            )
            return
        started = time.monotonic()
        try:
            result = _complete_chat(body, self.server.args)
        except BridgeError as exc:
            headers = {}
            if exc.retry_after is not None:
                headers["Retry-After"] = str(max(0, int(exc.retry_after)))
            LOG.warning(
                "chat completion failed code=%s status=%s elapsed_ms=%d",
                exc.code,
                exc.status,
                round((time.monotonic() - started) * 1000),
            )
            self._json(
                exc.status,
                {
                    "error": {
                        "message": exc.message,
                        "type": "rate_limit_error" if exc.status == 429 else "bridge_error",
                        "code": exc.code,
                    }
                },
                headers,
            )
            return
        except Exception:
            LOG.exception("chat completion crashed")
            self._json(
                500,
                {
                    "error": {
                        "message": "OpenCode bridge failed",
                        "type": "bridge_error",
                        "code": "provider_error",
                    }
                },
            )
            return
        LOG.info(
            "chat completion model=%s elapsed_ms=%d",
            result["model"],
            round((time.monotonic() - started) * 1000),
        )
        self._json(200, result)

    def log_message(self, fmt: str, *args: Any) -> None:
        LOG.info("%s - %s", self.address_string(), fmt % args)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default=os.getenv("OPENCODE_BRIDGE_HOST", "127.0.0.1"))
    parser.add_argument("--port", type=int, default=int(os.getenv("OPENCODE_BRIDGE_PORT", "18090")))
    parser.add_argument(
        "--service-file",
        default=os.getenv("OPENCODE_SERVICE_FILE", DEFAULT_STATE_FILE),
    )
    parser.add_argument("--provider", default=os.getenv("OPENCODE_PROVIDER", "opencode"))
    parser.add_argument(
        "--model",
        default=os.getenv("OPENCODE_BRIDGE_MODEL", "deepseek-v4.1-flash-free"),
    )
    parser.add_argument("--variant", default=os.getenv("OPENCODE_BRIDGE_VARIANT", "default"))
    parser.add_argument("--agent", default=os.getenv("OPENCODE_BRIDGE_AGENT", "build"))
    parser.add_argument("--directory", default=os.getenv("OPENCODE_BRIDGE_DIRECTORY", "/tmp"))
    parser.add_argument(
        "--timeout",
        type=float,
        default=float(os.getenv("OPENCODE_BRIDGE_TIMEOUT_SECONDS", "170")),
    )
    args = parser.parse_args()
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )
    server = ThreadingHTTPServer((args.host, args.port), Handler)
    server.args = args
    LOG.info(
        "Listening on http://%s:%d with provider=%s model=%s",
        args.host,
        args.port,
        args.provider,
        args.model,
    )
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
