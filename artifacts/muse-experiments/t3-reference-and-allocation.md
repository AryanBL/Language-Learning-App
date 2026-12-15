# T3.1 and T3.2 offline verification

The experiment script ran against an in-process HTTPX mock. Each invocation sent one mock POST and saved the same JSON body the mock received. Checks covered usage, monotonic request time, allocation, raw model output, and validation artifacts. T3.1 used a locally normalized historical sample. T3.2 used the same sample to exercise the artifact path with a response that did not match its new allocation. Live provider behavior remains unmeasured.

## T3.1 reference replay

Each replay used the saved allocation and a fresh copy of the draft. The only edits mapped A, B, C and D to a, b, c and d within a single multiple-choice question, including its answer reference. The diagnostic checked ownership and collisions, then inverted the mapping and compared the result with the original draft. All original results and generated content were preserved.

| Saved run | Pydantic after mapping | Assembly after mapping | Canonical validation after mapping |
| --- | --- | --- | --- |
| 20261214T085925Z-T1 | Pass | Pass | Pass |
| 20261214T091726Z-T3 | Pass | Pass | Pass |
| 20261214T091954Z-T3 | Pass | Pass | Pass |
| 20261214T092054Z-T3 | Pass | Pass | Fails with `extractive_key` in `q-b-4` |

The last draft supplies `Sunday` as an accepted extract with `ignore_case: true`. The backend expects the frozen variant to already be normalized to `sunday`. The replay preserved the original extract.

The exact final T3.1 schema accepted the lower-case sample and separately rejected uppercase option and answer references. Assembly rejected a duplicate option reference with `duplicate_reference` and an answer outside its question’s options with `invalid_reference`.

Matching headings also use symbolic group, paragraph, and heading references. Reference identification has local option and answer references, as well as paragraph references in its expression and referent. Paragraph IDs, evidence anchors, and TFNG absence searches share the lowercase reference contract. Their namespaces and sizes vary, so these fields retain the prompt instruction and backend validation. TFNG judgment codes remain uppercase by design. Extractive keys remain passage text governed by their own normalization rules.

## T3.2 joint allocation

Seeds 0 through 99 all produced feasible allocations for each blueprint in English and French. The verifier checked seed reproducibility, per-passage and module family and competency quotas, eligible genres and topics, distinct passage genres and topics, and the proposed compatibility for every slot. Slot order is excluded from profile counts. Coverage below counts distinct competencies observed over 100 seeds. English and French produced the same counts because each pair shares its allocation blueprint.

| Blueprint | Valid seeds per language | Distinct family mixes | Distinct joint profiles | Genre/topic pairs | Competencies observed |
| --- | ---: | ---: | ---: | ---: | --- |
| screening | 100/100 | 87 | 100 | 32 | R01, R02, R03, R04, R05, R06 |
| A1 | 100/100 | 35 | 96 | 51 | R01, R02, R03, R06 |
| A2 | 100/100 | 86 | 98 | 49 | R01, R02, R03, R05, R06 |
| B1 | 100/100 | 93 | 99 | 54 | R01, R02, R03, R04, R05, R06 |
| B2 | 100/100 | 95 | 100 | 53 | R01, R02, R03, R04, R05, R06, R07, R08 |
| C1 | 100/100 | 77 | 100 | 55 | R01, R02, R03, R04, R05, R06, R07, R08, R09 |
| C2 | 100/100 | 84 | 100 | 56 | R01, R02, R03, R04, R05, R06, R07, R08, R09 |

All six families appeared across the 11,200 slots.

| Family | Slots |
| --- | ---: |
| MATCHING_HEADINGS | 960 |
| MULTIPLE_CHOICE | 2,792 |
| REFERENCE_IDENTIFICATION | 1,292 |
| SENTENCE_COMPLETION | 2,020 |
| SHORT_ANSWER | 1,992 |
| TRUE_FALSE_NOT_GIVEN | 2,144 |

These counts describe the tested seeds. They do not measure educational quality or establish uniform sampling. The existing blueprint and candidate checks constrain generated passage text, evidence, and answer validity after allocation. [Per-language counts and exact replay errors](t3-reference-and-allocation-results.json).
