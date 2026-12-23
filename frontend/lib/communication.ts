export const TRACE_ENABLED = process.env.NEXT_PUBLIC_COMMUNICATION_TRACE === "1";
export const TRACE_HEADER = "X-Client-Trace-ID";

const COLLECTOR_PATH = "/api/_debug/communication";
const MAX_PENDING = 200;
const BATCH_SIZE = 20;

const methods = ["GET", "HEAD", "POST", "PUT", "PATCH", "DELETE", "OPTIONS", "OTHER"] as const;
type Method = typeof methods[number];
export type Outcome = "ok" | "http" | "timeout" | "network" | "cancelled" | "invalid_response";
type EventName = "request_start" | "request_end" | "media_load_start" | "media_loaded" | "media_error";
type Source = "browser" | "nextjs";

export type ClientTraceEvent = {
  timestamp: string;
  source: Source;
  event: EventName;
  transport: "json" | "audio" | "media";
  method: Method;
  route: string | null;
  client_trace_id: string;
  request_id?: string | null;
  status?: number | null;
  elapsed_ms?: number;
  outcome?: Outcome;
};

export type TraceSink = { source: Source; enqueue: (event: ClientTraceEvent) => void };

// Match only known route shapes so identifiers, typos and query values stay out of events.
const PRACTICE_AUDIO = "/api/practice/{param}/audio";
const routes = [
  ...["register", "resend", "verify", "login", "logout", "me", "learner"].map(part => `/api/auth/${part}`),
  "/api/me/active-profile",
  "/api/me/settings",
  "/api/profiles",
  "/api/profiles/{param}",
  "/api/profiles/{param}/preferences",
  "/api/profiles/{param}/attempts",
  "/api/profiles/{param}/diagnostics",
  "/api/profiles/{param}/writing-v2",
  "/api/profiles/{param}/roadmaps",
  "/api/profiles/{param}/roadmaps/{param}/accept",
  "/api/profiles/{param}/roadmaps/{param}/practice",
  "/api/diagnostics/{param}",
  "/api/diagnostics/{param}/archive",
  "/api/attempts/{param}",
  "/api/attempts/{param}/process",
  ...["response", "audio", "audio-error"].map(part => `/api/attempts/{param}/items/{param}/${part}`),
  "/api/attempts/{param}/reading/v4/phases",
  "/api/attempts/{param}/reading/v4/decision",
  ...["start", "draft", "submit", "expire"].map(part => `/api/attempts/{param}/reading/v4/phases/{param}/${part}`),
  "/api/attempts/{param}/reading/stage",
  "/api/attempts/{param}/reading/archive",
  ...["start", "draft", "submit", "expire"].map(part => `/api/attempts/{param}/reading/stages/{param}/${part}`),
  "/api/writing-v2/{param}",
  ...["next", "retry", "finish", "archive"].map(part => `/api/writing-v2/{param}/${part}`),
  "/api/writing-v2/{param}/tasks/{param}/draft",
  "/api/writing-v2/{param}/tasks/{param}/submit",
  "/api/practice/{param}",
  "/api/practice/{param}/process",
  "/api/practice/{param}/response",
  PRACTICE_AUDIO,
  "/health",
  "/health/ready",
].map(route => ({ route, pattern: new RegExp(`^${route.replaceAll("{param}", "[^/]+")}/?$`) }));

function traceId() {
  return globalThis.crypto?.randomUUID?.();
}

export function beginRequestTrace(sink: TraceSink, path: string, method: string, transport: "json" | "audio") {
  const id = traceId();
  if (!id) return;
  const started = performance.now();
  const verb = method.toUpperCase() as Method;
  const pathname = path.split(/[?#]/, 1)[0];
  const base = {
    source: sink.source,
    transport,
    method: methods.includes(verb) ? verb : "OTHER" as const,
    route: routes.find(entry => entry.pattern.test(pathname))?.route ?? null,
    client_trace_id: id,
  };
  sink.enqueue({ ...base, event: "request_start", timestamp: new Date().toISOString() });
  return {
    id,
    end(response: Response | undefined, outcome: Outcome) {
      const requestId = response?.headers.get("X-Request-ID");
      sink.enqueue({
        ...base,
        event: "request_end",
        timestamp: new Date().toISOString(),
        elapsed_ms: Math.min(86_400_000, Math.round(performance.now() - started)),
        request_id: requestId && /^[a-f0-9]{12}$/.test(requestId) ? requestId : null,
        status: response?.status || null,
        outcome,
      });
    },
  };
}

export function createTraceQueue(api: string, source: Source, origin?: string) {
  let pending: ClientTraceEvent[] = [];
  let sending = false;
  let timer: ReturnType<typeof setTimeout> | undefined;
  let backoff = 0;

  function schedule() {
    if (timer !== undefined || sending || !pending.length) return;
    timer = setTimeout(() => { void flush(); }, backoff || 250);
    if (typeof timer === "object") timer.unref();
  }

  async function flush() {
    if (sending || !pending.length) return;
    clearTimeout(timer);
    timer = undefined;
    sending = true;
    const events = pending.splice(0, BATCH_SIZE);
    let retry = false;
    try {
      const headers = new Headers({ "Content-Type": "application/json" });
      if (origin) headers.set("Origin", origin);
      const response = await fetch(api + COLLECTOR_PATH, {
        method: "POST",
        headers,
        body: JSON.stringify({ events }),
        credentials: "omit",
        cache: "no-store",
        keepalive: source === "browser",
        signal: AbortSignal.timeout(3000),
      });
      retry = response.status >= 500 || response.status === 408 || response.status === 429;
    } catch {
      retry = true;
    } finally {
      if (retry) pending = [...events, ...pending].slice(-MAX_PENDING);
      backoff = retry ? Math.min(backoff * 2 || 1000, 10000) : 0;
      sending = false;
      schedule();
    }
  }

  return {
    source,
    enqueue(event: ClientTraceEvent) {
      if (pending.length === MAX_PENDING) pending.shift();
      pending.push(event);
      schedule();
    },
    flush,
  };
}

let browserQueue: ReturnType<typeof createTraceQueue> | undefined;

export function browserTrace(api: string): TraceSink | undefined {
  if (!TRACE_ENABLED || typeof window === "undefined") return;
  if (!browserQueue) {
    const queue = createTraceQueue(api, "browser");
    const flush = () => { void queue.flush(); };
    window.addEventListener("online", flush);
    window.addEventListener("pagehide", flush);
    browserQueue = queue;
  }
  return browserQueue;
}

export function practiceAudioTrace(api: string, path: string) {
  const sink = browserTrace(api);
  const id = sink && traceId();
  return {
    url: api + path + (id ? `?__client_trace=${id}` : ""),
    record(event: "media_load_start" | "media_loaded" | "media_error") {
      if (!id || !sink) return;
      sink.enqueue({
        timestamp: new Date().toISOString(), source: sink.source, event, transport: "media",
        method: "GET", route: PRACTICE_AUDIO, client_trace_id: id,
      });
    },
  };
}
