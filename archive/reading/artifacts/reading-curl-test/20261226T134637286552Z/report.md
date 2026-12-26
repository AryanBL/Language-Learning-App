# Reading V2 — direct OpenRouter cURL test report

- UTC: 2026-12-26T13:46:40.852702+00:00
- Mode: live
- Result: **FAILED / BLOCKED**
- Detail: 01-generation: HTTP 429; stopped without retry
- Model: `z-ai/glm-5.3:free`
- Route: `decart/fp4`
- Inference POST attempts: 1/2
- Completion cap: 12000
- Generation temperature / effort: 0.25 / low
- Review effort: medium; temperature omitted

## Preflight checks

| operation | model | route | free_requests_remaining | zero_price_verified |
| --- | --- | --- | --- | --- |
| preflight | z-ai/glm-5.3:free | decart/fp4 | 49 | True |

## Request outcomes

| operation | http_status | curl_exit | finish_reason | json_valid | schema_valid | latency_seconds | prompt_tokens | completion_tokens | reasoning_tokens | total_tokens | cost | model | upstream |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01-generation | 429 | 0 | not reported | not reported | not reported | 1.052 | not reported | not reported | not reported | not reported | not reported | not reported | not reported |

## Local checks

- Passage word counts (approximate): `{}`
- Review quality flags and findings pass: None

| question | agrees | reason |
| --- | --- | --- |

## Defect and metric details

```json
[
  {
    "operation": "preflight",
    "model": "z-ai/glm-5.3:free",
    "route": "decart/fp4",
    "free_requests_remaining": 49,
    "zero_price_verified": true
  },
  {
    "operation": "01-generation",
    "http_status": 429,
    "curl_exit": 0,
    "latency_seconds": 1.052
  }
]
```

## Scope and limitations

- cURL calls target OpenRouter, not the application backend. No database or application configuration is changed.
- Local checks reproduce the Postman checks and add basic reviewer evidence/reference checks. They do not execute the full Python canonical validators, duplicate checks, refinement or transactional bank approval.
- No inference retries, paid fallback or additional inference are performed. Missing usage is reported as unknown, not zero.
- Raw requests, responses and drafts are local test artifacts and may contain private assessment keys. Do not commit or publish them.
- A passing direct test is not evidence of psychometric validity or production readiness.
