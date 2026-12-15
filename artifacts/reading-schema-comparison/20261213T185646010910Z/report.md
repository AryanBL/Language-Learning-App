# Reading schema comparison

- Created (UTC): 2026-12-13T18:56:46.140738+00:00
- Mode: live cURL
- Inference POSTs: 0/6
- Model: `meta/muse-ember-1.1:free`
- Inference parameters: unchanged from `reading_v2_curl_test.py` (temperature 0.25, reasoning low, max tokens 12000)
- Provider restrictions: Meta route only; `allow_fallbacks=false`; zero-price caps retained

| Experiment | Schema change | JSON | Schema | Latency (s) | Prompt tokens | Completion tokens | Reasoning tokens | Total tokens | Cost |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A | Original array-based schema | — | — | unknown | unknown | unknown | unknown | unknown | unknown |
| B | Exact array-length constraints | — | — | unknown | unknown | unknown | unknown | unknown | unknown |
| C | Required slot-specific objects and predetermined question families | — | — | unknown | unknown | unknown | unknown | unknown | unknown |

## Validation details

```json
[
  {
    "operation": "error",
    "detail": "RuntimeError: Preflight failed: curl=6, HTTP=0"
  }
]
```

Each fixture replay validates the captured generation content against that experiment's transmitted schema. Validation failures are retained in the row and do not trigger inference retries.
Offline fixture runs perform no network requests. Live runs require current model, endpoint pricing and free quota verification before the first inference POST; preflight requires quota for all three experiments. The script enforces a six POST maximum.
