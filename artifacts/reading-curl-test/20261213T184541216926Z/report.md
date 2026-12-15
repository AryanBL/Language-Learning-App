# Reading V2 — direct OpenRouter cURL test report

- UTC: 2026-12-13T18:46:03.267914+00:00
- Mode: live
- Result: **FAILED / BLOCKED**
- Detail: Incorrect question slots
- Model: `meta/muse-ember-1.1:free`
- Route: `meta`
- Inference POST attempts: 1/2
- Completion cap: 12000
- Generation temperature / effort: 0.25 / low
- Review effort: medium; temperature omitted

## Preflight checks

| operation | model | route | free_requests_remaining | zero_price_verified |
| --- | --- | --- | --- | --- |
| preflight | meta/muse-ember-1.1:free | meta | 25 | True |

## Request outcomes

| operation | http_status | curl_exit | finish_reason | json_valid | schema_valid | latency_seconds | prompt_tokens | completion_tokens | reasoning_tokens | total_tokens | cost | model | upstream |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01-generation | 200 | 0 | stop | True | True | 20.123 | 4653 | 3957 | 2779 | 8610 | 0 | meta/muse-ember-1.1:free | Meta |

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
    "model": "meta/muse-ember-1.1:free",
    "route": "meta",
    "free_requests_remaining": 25,
    "zero_price_verified": true
  },
  {
    "operation": "01-generation",
    "http_status": 200,
    "curl_exit": 0,
    "latency_seconds": 20.123,
    "model": "meta/muse-ember-1.1:free",
    "upstream": "Meta",
    "finish_reason": "stop",
    "prompt_tokens": 4653,
    "completion_tokens": 3957,
    "reasoning_tokens": 2779,
    "total_tokens": 8610,
    "cost": 0,
    "json_valid": true,
    "schema_valid": true
  }
]
```

## Scope and limitations

- cURL calls target OpenRouter, not the application backend. No database or application configuration is changed.
- Local checks reproduce the Postman checks and add basic reviewer evidence/reference checks. They do not execute the full Python canonical validators, duplicate checks, refinement or transactional bank approval.
- No inference retries, paid fallback or additional inference are performed. Missing usage is reported as unknown, not zero.
- Raw requests, responses and drafts are local test artifacts and may contain private assessment keys. Do not commit or publish them.
- A passing direct test is not evidence of psychometric validity or production readiness.
