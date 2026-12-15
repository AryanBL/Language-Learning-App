# Reading schema comparison

- Created (UTC): 2026-12-13T18:57:54.054346+00:00
- Mode: live cURL
- Inference POSTs: 3/6
- Model: `meta/muse-ember-1.1:free`
- Inference parameters: unchanged from `reading_v2_curl_test.py` (temperature 0.25, reasoning low, max tokens 12000)
- Provider restrictions: Meta route only; `allow_fallbacks=false`; zero-price caps retained

| Experiment | Schema change | JSON | Schema | Latency (s) | Prompt tokens | Completion tokens | Reasoning tokens | Total tokens | Cost |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A | Original array-based schema | True | True | 25.448 | 4653 | 4214 | 2445 | 8867 | 0 |
| B | Exact array-length constraints | True | True | 27.986 | 4673 | 5645 | 3897 | 10318 | 0 |
| C | Required slot-specific objects and predetermined question families | — | — | unknown | unknown | unknown | unknown | unknown | unknown |

## Validation details

```json
[
  {
    "operation": "preflight",
    "model": "meta/muse-ember-1.1:free",
    "route": "meta",
    "free_requests_remaining": 24,
    "zero_price_verified": true,
    "paid_fallback_disabled": true
  },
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
    "operation": "error",
    "detail": "RuntimeError: C failed: curl=0, HTTP=400"
  }
]
```

Each fixture replay validates the captured generation content against that experiment's transmitted schema. Validation failures are retained in the row and do not trigger inference retries.
Offline fixture runs perform no network requests. Live runs require current model, endpoint pricing and free quota verification before the first inference POST; preflight requires quota for all three experiments. The script enforces a six POST maximum.
