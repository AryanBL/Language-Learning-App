import { beginRequestTrace, browserTrace, TRACE_HEADER, type Outcome, type TraceSink } from "./communication";

export const API = (
  typeof window === "undefined"
    ? process.env.INTERNAL_API_URL?.trim() ||
      process.env.NEXT_PUBLIC_API_URL?.trim() ||
      "http://localhost:8000"
    : ""
).replace(/\/+$/, "");

export type Account = { id: string; email: string; role: string; verified_at: string | null };

export class ApiError extends Error {
  constructor(
    public status: number,
    message: string,
    public kind: "http" | "timeout" | "network" | "invalid_response" = "http",
    public requestId: string | null = null,
  ) {
    super(message);
  }
}

export type ApiOptions = RequestInit & { timeoutMs?: number };

function transportKind(signal: AbortSignal) {
  if (!signal.aborted) return "network";
  return signal.reason?.name === "TimeoutError" ? "timeout" : "cancelled";
}

function transportError(cause: unknown, signal: AbortSignal) {
  const kind = transportKind(signal);
  if (kind === "cancelled") return cause;
  if (kind === "timeout") return new ApiError(0, "Request timed out. Try again.", kind);
  return new ApiError(0, "Could not reach the API. Check your connection.", kind);
}

async function request<T>(
  path: string,
  { timeoutMs, ...options }: ApiOptions,
  transport: "json" | "audio",
  readResponse: (response: Response, signal: AbortSignal) => Promise<T>,
  sink = browserTrace(API),
): Promise<T> {
  const headers = new Headers(options.headers);
  if (options.body != null && !headers.has("Content-Type")) {
    headers.set("Content-Type", "application/json");
  }
  const read = !options.method || /^(GET|HEAD)$/i.test(options.method);
  const signal = options.signal ?? AbortSignal.timeout(timeoutMs ?? (read ? 15000 : 30000));
  const trace = sink && beginRequestTrace(sink, path, options.method ?? "GET", transport);
  if (trace) headers.set(TRACE_HEADER, trace.id);
  let response: Response | undefined;
  let outcome: Outcome = "ok";
  try {
    response = await fetch(`${API}${path}`, {
      ...options, signal, headers, credentials: "include", cache: "no-store",
    }).catch(cause => { throw transportError(cause, signal); });
    return await readResponse(response, signal);
  } catch (cause) {
    outcome = cause instanceof ApiError ? cause.kind : transportKind(signal);
    throw cause;
  } finally {
    trace?.end(response, outcome);
  }
}

async function readJson<T>(response: Response, signal: AbortSignal): Promise<T> {
  const requestId = response.headers.get("X-Request-ID");
  const data: unknown = await response.json().catch(cause => {
    if (!(cause instanceof SyntaxError)) throw transportError(cause, signal);
    if (response.ok) {
      throw new ApiError(response.status, "The API returned invalid JSON.", "invalid_response", requestId);
    }
    return null;
  });
  if (!response.ok) {
    const message = typeof data === "object" && data !== null && "detail" in data
      && typeof data.detail === "string" ? data.detail : `Request failed (${response.status})`;
    throw new ApiError(response.status, message, "http", requestId);
  }
  if (data === null) {
    throw new ApiError(response.status, "The API returned an empty result.", "invalid_response", requestId);
  }
  return data as T;
}

export function api<T>(path: string, options: ApiOptions = {}, sink?: TraceSink): Promise<T> {
  return request(path, options, "json", readJson<T>, sink);
}

export function downloadAudio(path: string, options: ApiOptions): Promise<Blob> {
  return request(path, options, "audio", async (response, signal) => {
    const requestId = response.headers.get("X-Request-ID");
    if (!response.ok) throw new ApiError(response.status, "Audio request failed", "http", requestId);
    if (!response.headers.get("Content-Type")?.startsWith("audio/")) {
      throw new ApiError(response.status, "The API returned invalid audio.", "invalid_response", requestId);
    }
    const blob = await response.blob().catch(cause => { throw transportError(cause, signal); });
    if (!blob.size) {
      throw new ApiError(response.status, "The audio response was empty", "invalid_response", requestId);
    }
    return blob;
  });
}

