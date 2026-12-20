import { after } from "next/server";
import { api, API, type ApiOptions } from "./api";
import { createTraceQueue, TRACE_ENABLED, type ClientTraceEvent } from "./communication";

const origin = process.env.FRONTEND_ORIGIN?.trim() || "http://localhost:3000";
const queue = createTraceQueue(API, "nextjs", origin);

export function serverApi<T>(path: string, options?: ApiOptions): Promise<T> {
  if (!TRACE_ENABLED) return api<T>(path, options);
  const events: ClientTraceEvent[] = [];
  after(() => {
    for (const event of events) queue.enqueue(event);
    return queue.flush();
  });
  return api<T>(path, options, { source: "nextjs", enqueue: event => events.push(event) });
}
