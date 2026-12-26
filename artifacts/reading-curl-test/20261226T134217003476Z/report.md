# Reading V2 — direct OpenRouter cURL test report

- UTC: 2026-12-26T13:42:20.193839+00:00
- Mode: live
- Result: **FAILED / BLOCKED**
- Detail: Selected free model/route not found
- Model: `google/gemma-4-26b-a4b-it:free`
- Route: `google`
- Inference POST attempts: 0/2
- Completion cap: 12000
- Generation temperature / effort: 0.25 / low
- Review effort: medium; temperature omitted

## Preflight checks

| operation | model | route | free_requests_remaining | zero_price_verified |
| --- | --- | --- | --- | --- |

## Request outcomes

| operation | http_status | curl_exit | finish_reason | json_valid | schema_valid | latency_seconds | prompt_tokens | completion_tokens | reasoning_tokens | total_tokens | cost | model | upstream |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

## Local checks

- Passage word counts (approximate): `{}`
- Review quality flags and findings pass: None

| question | agrees | reason |
| --- | --- | --- |

## Defect and metric details

```json
[]
```

## Scope and limitations

- cURL calls target OpenRouter, not the application backend. No database or application configuration is changed.
- Local checks reproduce the Postman checks and add basic reviewer evidence/reference checks. They do not execute the full Python canonical validators, duplicate checks, refinement or transactional bank approval.
- No inference retries, paid fallback or additional inference are performed. Missing usage is reported as unknown, not zero.
- Raw requests, responses and drafts are local test artifacts and may contain private assessment keys. Do not commit or publish them.
- A passing direct test is not evidence of psychometric validity or production readiness.
