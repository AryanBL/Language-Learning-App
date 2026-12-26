# Reading V2 — direct OpenRouter cURL test report

- UTC: 2026-12-26T13:43:54.079955+00:00
- Mode: live
- Result: **FAILED / BLOCKED**
- Detail: Incorrect question slots
- Model: `prime-intellect/intellect-4:free`
- Route: `primeintellect/mxfp8`
- Inference POST attempts: 1/2
- Completion cap: 12000
- Generation temperature / effort: 0.25 / low
- Review effort: medium; temperature omitted

## Preflight checks

| operation | model | route | free_requests_remaining | zero_price_verified |
| --- | --- | --- | --- | --- |
| preflight | prime-intellect/intellect-4:free | primeintellect/mxfp8 | 50 | True |

## Request outcomes

| operation | http_status | curl_exit | finish_reason | json_valid | schema_valid | latency_seconds | prompt_tokens | completion_tokens | reasoning_tokens | total_tokens | cost | model | upstream |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01-generation | 200 | 0 | stop | True | True | 45.394 | 3491 | 6390 | 5742 | 9881 | 0 | prime-intellect/intellect-4:free | PrimeIntellect |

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
    "model": "prime-intellect/intellect-4:free",
    "route": "primeintellect/mxfp8",
    "free_requests_remaining": 50,
    "zero_price_verified": true
  },
  {
    "operation": "01-generation",
    "http_status": 200,
    "curl_exit": 0,
    "latency_seconds": 45.394,
    "model": "prime-intellect/intellect-4:free",
    "upstream": "PrimeIntellect",
    "finish_reason": "stop",
    "prompt_tokens": 3491,
    "completion_tokens": 6390,
    "reasoning_tokens": 5742,
    "total_tokens": 9881,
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
