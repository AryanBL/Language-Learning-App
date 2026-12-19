export const API = (process.env.NEXT_PUBLIC_API_URL?.trim() || "http://localhost:8000")
  .replace(/\/+$/, "");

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

export async function api<T>(
  path: string,
  { timeoutMs, ...options }: RequestInit & { timeoutMs?: number } = {},
): Promise<T> {
  const headers = new Headers(options.headers);
  if (options.body != null && !headers.has("Content-Type")) {
    headers.set("Content-Type", "application/json");
  }
  const read = !options.method || /^(GET|HEAD)$/i.test(options.method);
  const signal = options.signal ?? AbortSignal.timeout(timeoutMs ?? (read ? 15000 : 30000));
  const transportError = (cause: unknown) => {
    if (signal.aborted && signal.reason?.name !== "TimeoutError") throw cause;
    return signal.aborted
      ? new ApiError(0, "Request timed out. Try again.", "timeout")
      : new ApiError(0, "Could not reach the API. Check your connection.", "network");
  };
  const response = await fetch(`${API}${path}`, {
    ...options, signal, headers, credentials: "include", cache: "no-store",
  }).catch(cause => { throw transportError(cause); });
  const requestId = response.headers.get("X-Request-ID");
  const data: unknown = await response.json().catch(cause => {
    if (!(cause instanceof SyntaxError)) throw transportError(cause);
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

