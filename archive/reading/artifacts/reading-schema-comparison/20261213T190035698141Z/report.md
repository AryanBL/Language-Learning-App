# Reading schema comparison

- Created (UTC): 2026-12-13T19:01:03.355016+00:00
- Mode: live cURL
- Inference POST attempts: 5 total across the initial run and C retry (A and B succeeded; C had one schema rejection, one rate limit, then succeeded). The retry invocation used 1 POST; six is the per-invocation hard ceiling.
- Model: `meta/muse-ember-1.1:free`
- Inference parameters: unchanged from `reading_v2_curl_test.py` (temperature 0.25, reasoning low, max tokens 12000)
- Provider restrictions: Meta route only; `allow_fallbacks=false`; zero-price caps retained

| Experiment | Schema change | JSON | Schema | Latency (s) | Prompt tokens | Completion tokens | Reasoning tokens | Total tokens | Cost |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A | Original array-based schema | True | True | 25.448 | 4653 | 4214 | 2445 | 8867 | 0 |
| B | Exact array-length constraints | True | True | 27.986 | 4673 | 5645 | 3897 | 10318 | 0 |
| C | Required slot-specific objects and predetermined question families | True | True | 25.488 | 5464 | 5302 | 3468 | 10766 | 0 |

## Validation details

```json
[
  {
    "experiment": "A",
    "source": "curl",
    "http_status": null,
    "latency_seconds": 25.448,
    "finish_reason": "stop",
    "model": "meta/muse-ember-1.1:free",
    "upstream": "Meta",
    "prompt_tokens": 4653,
    "completion_tokens": 4214,
    "reasoning_tokens": 2445,
    "total_tokens": 8867,
    "cost": 0,
    "json_valid": true,
    "schema_valid": true,
    "validation_errors": [],
    "zero_cost_reported": true
  },
  {
    "experiment": "B",
    "source": "curl",
    "http_status": null,
    "latency_seconds": 27.986,
    "finish_reason": "stop",
    "model": "meta/muse-ember-1.1:free",
    "upstream": "Meta",
    "prompt_tokens": 4673,
    "completion_tokens": 5645,
    "reasoning_tokens": 3897,
    "total_tokens": 10318,
    "cost": 0,
    "json_valid": true,
    "schema_valid": true,
    "validation_errors": [],
    "zero_cost_reported": true
  },
  {
    "operation": "preflight",
    "model": "meta/muse-ember-1.1:free",
    "route": "meta",
    "free_requests_remaining": 22,
    "zero_price_verified": true,
    "paid_fallback_disabled": true
  },
  {
    "experiment": "C",
    "source": "curl",
    "http_status": null,
    "latency_seconds": 25.488,
    "finish_reason": "stop",
    "model": "meta/muse-ember-1.1:free",
    "upstream": "Meta",
    "prompt_tokens": 5464,
    "completion_tokens": 5302,
    "reasoning_tokens": 3468,
    "total_tokens": 10766,
    "cost": 0,
    "json_valid": true,
    "schema_valid": true,
    "validation_errors": [],
    "zero_cost_reported": true
  }
]
```

Each successful response is validated against that experiment's transmitted schema. C first received a schema rejection; after correction, Meta returned a 60-second `Retry-After` rate limit. The single C retry succeeded; paid fallback was not used.
This combined live run verified zero pricing, free quota, and Meta routing before inference. Paid fallback was disabled throughout. The six POST cap applies per script invocation; five POST attempts were used across the initial run and the single C retry invocation.
