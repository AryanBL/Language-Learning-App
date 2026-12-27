# December 27 Reading v2.6.0 free-provider inventory

This inventory records which free inference routes were confirmed eligible for
the December 27 Reading v2.6.0 live campaign, which were excluded, and why.
Discovery read the public
[awesome-free-llm-apis](https://github.com/mnfst/awesome-free-llm-apis) list at
commit `6e244868c39cc2b2bad6006959caa4f32472a2fc` (`lastUpdated` 2026-11-15),
the providers' official documentation, and the live `/models` catalogs. No
provider was contacted for inference during discovery.

## Method and guardrails

- Preflight discovery made eight separate model-catalog GET requests; none
  counted against the 60-POST inference cap. All returned HTTP 200:
  OpenRouter (464 models), Kilo authenticated and anonymous (486 each), OpenCode
  (111), NVIDIA NIM (33), Gemini native (50), Gemini OpenAI-compatible (75), and
  OVHcloud anonymous (33).
- Only routes with an explicit zero-price/free-tier basis were eligible.
  Paid routes, billing-ambiguous routes, and unconfirmed "free-looking" names
  were excluded. No 402 response was retried and no paid fallback, credit, or
  account was used.
- Campaign requests used only OpenRouter `:free` and Kilo free-pool routes.
  Responses reported cost `0` in all 51 returned usage records: 269,079 input
  tokens, 53,844 output tokens, 322,923 total tokens, and 0 reasoning tokens
  across OpenRouter (155,282 / 29,201) and Kilo (113,797 / 24,643). Nine error
  responses supplied no usage.
- Credentials and headers were not written to artifacts or reports. The
  ignored `key.txt` was untouched and remains untracked.

## Confirmed zero-cost providers

| Provider | Zero-cost evidence | Limits and data handling | Campaign use |
| --- | --- | --- | --- |
| OpenRouter `:free` | Official catalog marked 14 `:free` routes at prompt/completion price `0`; [limits documentation](https://openrouter.ai/docs/api-reference/limits) | 20 requests/minute and 50 requests/day shared across free models, unless the account has purchased at least 10 credits. Free providers may log prompts for training. | 30 POSTs; 26 Super VL, 2 Lightning, 2 Gemma 4 31B. |
| Kilo Code free pool | Catalog showed zero-priced free routes for both authenticated and anonymous catalog reads; [Kilo authentication documentation](https://kilo.ai/docs/gateway/authentication) | 200 requests/hour per IP; no API key required for free models. Kilo warns that prompts and outputs may be logged, and NVIDIA's free endpoints state trial use only and logging for security and product improvement. | 30 POSTs; 14 Super VL, 9 Solar Mini, 4 Intellect, 1 each of Lightning, Particle, and Ultra. |

### Confirmed zero-cost route observations

| Route | Availability in catalog | Observed campaign behavior |
| --- | --- | --- |
| `nvidia/nemotron-3.5-super-vl:free` | OpenRouter and Kilo; `response_format` and structured-output parameters listed | Most consistent free route tested. Produced the only approved v2.6.0 module (OpenRouter B2) and accepted passage length repairs. Reviewer role remained unreliable: 2 schema-valid review objects across 15 OpenRouter review POSTs. |
| `upstage/solar-mini-4-5-free` | Kilo only; no `response_format` listed | Returned HTTP 200 for passages and questions, but passages were persistently overlong (830–952 words) and compression repairs stayed over 750 words. Review output was schema-invalid in its single benchmark probe. |
| `nvidia/nemotron-3.5-lightning:free` | OpenRouter and Kilo; no `response_format` listed in the observed OpenRouter catalog | OpenRouter rejected `json_object` with a parameter-routing HTTP 404. The bounded compatibility retry with `prompt_json` returned HTTP 200, but its content failed JSON decoding. Kilo returned schema-invalid review output. |
| `google/gemma-4-31b-it:free` | OpenRouter only | Two passage POSTs both returned upstream HTTP 429 rate limits; no content was obtained. |
| `prime-intellect/intellect-4:free` | OpenRouter and Kilo; `response_format` listed | Four Kilo review POSTs returned HTTP 400 with `Reasoning is mandatory for this endpoint and cannot be disabled`. This conflicts with the mandatory nonreasoning policy, so the route is not usable for those roles without an explicit policy decision. |
| `particle-ai/particle-1:free` | OpenRouter and Kilo; `response_format` listed | One Kilo review POST returned HTTP 429; no content. |
| `nvidia/nemotron-3-ultra-550b-a55b:free` | OpenRouter and Kilo; no `response_format` listed | One Kilo review POST in `prompt_json` returned HTTP 404 with an upstream "Function ... not found for account" error. |
| `kilo-auto/free` | Kilo; reasoning parameter listed, no `response_format` | Excluded from v2.6.0 generation because the capability policy requires explicit nonreasoning control and the opaque router is documented as incompatible with that policy; the earlier reconciliation also recorded a reasoning-only response and prompt-logging warning. |

Other zero-priced catalog routes were visible but not dispatched during the
campaign, including OpenRouter/Kilo Gemma 4 26B, GLM 5.3, Recursive Flint,
Liquid LFM, Scaledown Toolcall, and Kilo's `kilo-auto/free` and stealth route.
Their free price was confirmed, but their Reading behavior was not tested.

## Excluded or unconfirmed providers

| Provider | Evidence checked | Why excluded |
| --- | --- | --- |
| OpenCode direct inference | `/models` returned HTTP 200 with 111 models, some named `free` | Not listed in the free-provider repository and no official zero-cost quota/billing confirmation was established. Treated as not confirmed zero-cost; no POSTs. |
| NVIDIA NIM direct | `/models` HTTP 200 (33 models); [NIM FAQ](https://forums.developer.nvidia.com/t/nvidia-nim-faq/300317) | Free use is tied to NVIDIA Developer Program membership, hosted endpoints are for prototyping/testing, and production use requires an NVIDIA AI Enterprise license. Membership and free-route eligibility were not confirmed; no POSTs. |
| Google Gemini direct | Native and OpenAI-compatible `/models` HTTP 200 (50 and 75 models); [Gemini terms](https://ai.google.dev/gemini-api/terms) and [available regions](https://ai.google.dev/gemini-api/docs/available-regions) | A free tier is documented, but free-tier prompts may improve Google products outside EEA/UK/Switzerland, regional terms differ, and per-model free limits are not published. Not confirmed suitable for production reading content; no POSTs. |
| OVHcloud AI Endpoints | Anonymous `/models` HTTP 200 (33 models) | The repository documents an anonymous 2 RPM/IP/model tier, but the observed catalog exposed non-zero prompt pricing on a listed model, and official zero-cost terms for inference could not be confirmed from the checked material. Excluded pending verification; no POSTs. |
| Cloudflare Workers AI | Repository documents 10,000 shared neurons/day and an account-scoped endpoint | No account ID was configured in the local credential material; the endpoint could not be called as configured. Excluded; no POSTs. |
| Groq and remaining repository providers | Repository lists free tiers for Groq and others (Aion Labs, Cohere, Z.AI, AxForge, CLōD, Gonka, Inpherio, LLM7.io, ModelScope, Runcrate, SiliconFlow, Vaaya) | No locally configured credential/route or official confirmation was established for these during the campaign. Not contacted; no POSTs. |

## Recommendations

1. Use only OpenRouter `:free` or Kilo free-pool routes for further authorized
   free evaluation, and treat the 50 requests/day OpenRouter and 200 requests/hour
   Kilo limits as campaign budgets shared across models.
2. Prefer OpenRouter `nvidia/nemotron-3.5-super-vl:free` for generation and
   refinement on current evidence. It is the only route that completed an
   isolated approval, but it needs substantial POST headroom and is not a
   reliable reviewer.
3. Do not deploy `kilo-auto/free`, Intellect, or routes without structured
   output under the current explicit-nonreasoning and typed-output safeguards
   without a separate policy and compatibility decision.
4. Do not treat Gemini, NVIDIA direct, OVHcloud, or Cloudflare as confirmed
   zero-cost production routes until their quota, billing, account, and prompt
   data-handling terms are explicitly accepted.
5. Because free routes may log prompts, keep only synthetic or non-confidential
   reading content in future free campaigns and continue excluding production
   data and credentials.
