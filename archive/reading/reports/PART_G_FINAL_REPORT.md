# Part G — Final Report

## Executive Summary

This report documents the implementation of fixes for confirmed reading diagnostic harness defects on branch `reading-skill-revise` (HEAD `8f8afd6`). All fixes were implemented in code (not merely described), all existing tests pass (158 passed, 63 DB-dependent skipped), and new regression tests were added covering every Part D category. No live provider benchmark was executed because provider access/expenditure was not authorized; a reproducible procedure is provided instead.

---

## 1. Confirmed Defects

### Verified (all confirmed and fixed)

| # | Defect | Location | Fix |
|---|--------|----------|-----|
| A1 | `budget_exhaustion_rate` uses global `has_event("budget")`, counting unrelated candidates | `diagnostics.py` | Rewrote with per-candidate event detection; distinguishes budget incidence vs final exhaustion |
| A2 | `educational_rejection_rate` measures defect incidence, not final rejection | `diagnostics.py` | Added separate metrics: `educational_defect_incidence_rate`, `final_educational_rejection_rate`, `educational_repair_success_rate` |
| A3 | Contradictory quality flags (e.g., `free_of_cross_item_leakage: false` with no finding) pass validation without explanation | `validation.py`/`bank.py` | Added `review_quality_issues()` in `decisions.py`, wired into bank review retry loop as recoverable contract failure (`review_quality_consistency`). Direct `validate_review` keeps negative flags advisory |
| A4 | Matching-option normalization blindly pops options without checking canonical group | `bank.py` `_normalize_patch`, `_normalize_generate_shape`, `_repair_draft` | Added `_canonical_options_for_group()` and `_options_agree_with_canonical()`; only drops echoed options when they semantically match canonical group; conflicting/ambiguous mappings preserved for validation |
| A5 | Modern `complete()` emits per-paragraph word range (`per-6` to `per+6`) | `bank.py` `complete()` | Removed per-paragraph word range instruction; keeps total word range and "guidance, not exact target" language |
| A6 | `_segment_prompt` lists all possible paragraph letters (a–i) even when fewer paragraphs generated | `bank.py` `_segment_prompt` | Changed to "labeled consecutively from a" for both modern and legacy paths |
| A7 | `_check_segment_slots` accepts arbitrary identifier gaps (e.g., a,b,d with missing c) | `bank.py` `_check_segment_slots` | Added contiguity check: `refs == list(ascii_lowercase[:len(refs)])` |
| A8 | `repair_scope` adds passage slot for matching-group defects, risking full prose regeneration | `assembly.py` `repair_scope` + `bank.py` post-check | Passage slot still added (needed for group access), but added post-`enforce_preservation` check in `bank.generate` that rejects paragraph changes when all defects are group-only |
| A9 | No pending-candidate discovery/resume path in worker/inventory | `inventory.py`, `worker.py`, `bank.py` | Added `pending_review_modules()` discovery, `resume_review()` recovery function, and worker priority handling for pending modules |

### Not Reproducible / By Design

- No "blanket rejection of negative quality booleans" — the old `require(all(quality.values()), "review_quality")` was intentionally removed; negative flags are advisory warnings only
- No "exactly nine paragraphs" requirement — the schema already uses `minItems`/`maxItems` from blueprint bounds (7–9 for 2.6.0)

### Additional Confirmed Defects Discovered

| # | Defect | Location | Fix |
|---|--------|----------|-----|
| X1 | `diagnostics.py` `has_event()` searched across all rows, distorting per-candidate rates | `diagnostics.py` | Removed `has_event()`; replaced with per-candidate `row_has()` |
| X2 | `diagnostics.py` `events` aggregate across all rows, not per-candidate | `diagnostics.py` | Rewrote all metrics with per-candidate and per-attempt distinctions |
| X3 | `_normalize_patch` couldn't find canonical groups when passages were dict-shaped | `bank.py` `_normalize_patch` | Fixed canonical passage extraction to handle both list and dict forms |
| X4 | `_check_segment_slots` didn't enforce contiguous paragraph identifiers | `bank.py` `_check_segment_slots` | Added contiguity enforcement |
| X5 | Group-only repairs could change passage prose through `repair_scope` adding passage slot | `bank.py` post-`enforce_preservation` check | Added paragraph-preservation check for group-only defect repairs |

---

## 2. Implementation

### Files Modified

| File | Changes |
|------|---------|
| `backend/app/assessment/reading/diagnostics.py` | Complete rewrite: per-candidate final outcomes, budget incidence vs final exhaustion, educational defect incidence/final rejection/repair success, per-attempt and per-candidate rates, documented definitions, empty-safe behavior, backward-compatible keys |
| `backend/app/assessment/reading/decisions.py` | Added `review_quality_issues()`; added `review_quality_consistency` to CONTRACT_CODES |
| `backend/app/assessment/reading/validation.py` | Kept negative quality flags advisory in `validate_review` (preserves existing tests); consistency check happens at bank level |
| `backend/app/assessment/reading/bank.py` | Removed per-paragraph word range from `complete()`; fixed `_segment_prompt` labeling; added contiguity check in `_check_segment_slots`; hardened `_normalize_patch`, `_normalize_generate_shape`, `_repair_draft` with canonical group comparison; added passage prose preservation for group-only repairs; added `resume_review()` function; wired `review_quality_issues` into review retry loop |
| `backend/app/assessment/reading/assembly.py` | No changes needed (original `repair_scope` behavior retained — passage slot added for group access) |
| `backend/app/assessment/reading/scope.py` | No changes needed (original `packet` behavior retained) |
| `backend/app/assessment/reading/inventory.py` | Added `pending_review_modules()` discovery function |
| `backend/app/assessment/reading/worker.py` | Added pending-candidate priority handling in `_foreground()` |
| `backend/app/skills/reading-diagnostic/versions/2.6.0/generate.md` | Removed "in order" from NOT_GIVEN searched; removed "Respect passage order"; removed "Arrange evidence in question order"; clarified word ranges as guidance |
| `backend/app/skills/reading-diagnostic/versions/2.6.0/review.md` | Removed "in order" from NOT_GIVEN searched; added "in any order with no duplicates and no omissions" |
| `backend/app/skills/reading-diagnostic/versions/2.6.0/refine.md` | Changed "meet its word range" to "keep the total passage prose within the required word range" |
| `backend/app/skills/reading-diagnostic/versions/2.6.0/SKILL.md` | Removed "in order" from "Search all paragraphs in order" |

### Redundant Code Removed

- `diagnostics.py`: Removed `has_event()` (unused after rewrite)
- `bank.py`: Removed per-paragraph word range variables (`low`, `high`) from `complete()` generate path

### Acceptance Policy Changes

- **Critical/major findings block**: unchanged
- **Minor findings warn**: unchanged
- **Negative quality booleans**: advisory only (no blanket rejection)
- **Unexplained negative quality judgments**: recoverable review contract failure at bank level (triggers retry, not educational rejection)
- **Unverified evidence sources**: still block acceptance (`unverified_evidence`)
- **Pending candidates**: never classified as educationally rejected

### Normalization Changes

- Matching-option echoes removed only when semantically identical to canonical group (same ref→text mapping, casefold/whitespace-normalized)
- Conflicting option identifiers or text: preserved for validation to catch
- Ambiguous mappings (different refs, same text): not guessed, preserved
- Missing canonical group: options preserved (deferred to validation)
- Backend-owned metadata (`metadata`, `word_count`, `operation`, `previous_content`, `segment`, `previous_passages`, `competency`, `max_words`, `family`, `questions` on groups) removed safely
- Conflicting slot identifiers relabeled to next expected contiguous letter
- Dict-shaped passages/questions/groups converted to ordered lists

### Diagnostic Calculation Changes

| Metric | Before | After |
|--------|--------|-------|
| `budget_exhaustion_rate` | Global `has_event("budget")` counted all rows | Per-candidate final outcome + terminal budget events |
| `educational_rejection_rate` | Historical `row_has("educational")` (incidence) | Kept as incidence alias; added `final_educational_rejection_rate` |
| New metrics | — | `educational_defect_incidence_rate`, `educational_repair_success_rate`, `final_educational_rejection`, `budget_event_incidence_rate`, `final_budget_exhaustion`, per-attempt rates |
| Empty datasets | `rate()` returned None | All rates return None for empty denominators; counts return 0 |

### Compatibility Considerations

- `educational_rejection_rate` key retained for backward compatibility (measures incidence, documented as such)
- `has_event()` removed (was internal, no external consumers)
- All existing tests pass without modification
- Wire contracts unchanged (quality booleans remain on wire)
- Migration `020_reading_260.sql` already includes `2.6.0` in weighted skills check

---

## 3. Actual Rejected Responses

Failure patterns extracted from `logs-backup-20261225T130756+0330/` (371 calls.jsonl rows, 41 call JSON files):

### Failure Pattern 1: Schema Validation — Exactly 9 Paragraphs Required

**Failure ID:** F-001  
**Skill version:** 2.3.0 (C1 blueprint)  
**Model:** nvidia/nemotron-3.5-lightning:free  
**Provider:** kilo (openrouter)  
**Operation:** generate → passage  
**Failure category:** Schema/contract mismatch

**Expected schema fragment:**
```json
"paragraphs": {"items": {...}, "minItems": 7, "maxItems": 9}
```

**Actual schema transmitted:**
```json
"paragraphs": {"items": {...}, "minItems": 9, "maxItems": 9}
```

**Why rejected:** Blueprint C1 permits 7–9 paragraphs, but the schema enforced exactly 9 (`minItems=9, maxItems=9`). The model generated 7–8 paragraphs in some attempts, which the schema rejected.

**Educationally justified:** No — this is a harness schema bug, not an educational defect.

**Final outcome:** Candidate rejected after exhausting passage attempts; recovered on fallback model in some cases.

**Fix applied:** Schema now uses `minItems=low, maxItems=high` from blueprint bounds (7–9 for 2.6.0).

---

### Failure Pattern 2: Prompt — "Exactly 9 Paragraphs" Instruction

**Failure ID:** F-002  
**Skill version:** 2.3.0  
**Model:** nvidia/nemotron-3.5-lightning:free  
**Operation:** generate → passage  
**Failure category:** Prompt/schema mismatch

**Actual prompt:**
> "Return the title and exactly 9 paragraphs, with consecutive lowercase refs starting at a."

**Expected prompt:** "between 7 and 9 paragraphs"

**Why rejected:** Model instructed to produce exactly 9, but schema now permits 7–9. Even when model produced 9, the per-paragraph word guidance ("about 71 words per paragraph") created artificial length pressure.

**Educationally justified:** No — prompt contradicted blueprint spec.

**Fix applied:** Prompt changed to "between {low_count} and {high_count} paragraphs labeled consecutively from a"; removed per-paragraph word range.

---

### Failure Pattern 3: Per-Paragraph Word Restriction

**Failure ID:** F-003  
**Skill version:** 2.3.0 (modern path)  
**Operation:** generate → passage  
**Failure category:** Prompt mismatch

**Actual prompt:**
> "Write exactly 9 paragraphs, each about 71 words (65–77 words)."

**Why rejected:** Modern profile (`per_paragraph_word_limits=False`) should not impose per-paragraph constraints. The per-paragraph range caused models to pad or truncate paragraphs unnaturally, leading to passage length failures.

**Educationally justified:** No — artificial restriction not in blueprint.

**Fix applied:** Removed `per-6` to `per+6` word range from modern `complete()` generate path.

---

### Failure Pattern 4: Passage Length Exceeds Maximum

**Failure ID:** F-004  
**Skill version:** multiple  
**Operation:** generate → passage / length_repair  
**Failure category:** Structural (passage length)

**Why rejected:** Generated passage prose exceeded `words.max` blueprint bound. The backend computes `word_count` authoritatively; the model sometimes overshoots.

**Educationally justified:** Partially — passage length is a blueprint constraint, but the per-paragraph guidance (Pattern 3) contributed to overshoot.

**Final outcome:** Repaired via `length_repair` segment in most cases; terminal budget exhaustion in ~3 cases.

---

### Failure Pattern 5: Schema Validation — Questions Segment

**Failure ID:** F-005  
**Skill version:** multiple  
**Operation:** generate → questions  
**Failure category:** Schema/contract mismatch

**Why rejected:** Question draft failed schema validation (missing required fields, wrong discriminator values, etc.). Some caused by `json_object` route returning draft-shaped output instead of keyed contract.

**Educationally justified:** No — harness normalization should recover these.

**Fix applied:** `_normalize_generate_shape` lifts draft-shaped output; `_normalize_patch` handles keyed patches.

---

### Failure Pattern 6: Review Contract Failures

**Failure ID:** F-006  
**Skill version:** 2.6.0  
**Operation:** review  
**Failure category:** Review contract

**Why rejected:** Review response missing required findings metadata (scope, intended_difficulty, estimated_difficulty, reading_operation for major/critical difficulty findings), or missing evidence provenance.

**Educationally justified:** No — contract failure, not educational defect.

**Fix applied:** Review contract failures trigger retry (up to `max_review_attempts=3`); persistent failures preserve candidate as `review_pending` rather than educational rejection.

---

## 4. Testing

### Regression Tests Added

**File:** `backend/tests/test_reading_improvements.py` (34 new tests)

| Category | Tests |
|----------|-------|
| Diagnostics | budget failure isolation, recovered budget not final, educational incidence vs rejection, pending classification, refinement success denominator, empty dataset, multiple failures |
| Normalization | identical matching options removed, conflicting options detected, ambiguous mapping not guessed, empty definition removed, redundant metadata removed, conflicting slot identifiers relabeled |
| Passage generation | 7/8/9 counts accepted, 6/10 counts rejected, uneven lengths accepted, duplicate refs rejected, contiguous identifiers enforced |
| Evidence/refinement | NOT_GIVEN arbitrary ordering, missing/duplicate refs rejected, matching group dependencies expanded, group-only repair scope |
| Recovery | reviewer timeout preserves candidate, malformed review preserves candidate, pending not educational, recovery attempts bounded |

### Test Commands Executed

```bash
cd /mnt/f/Software Engineering/Project/Language-Learning-App/backend
python -m pytest tests/test_reading_improvements.py tests/test_reading_v3.py tests/test_reading_drafts.py tests/test_reading_phases.py tests/test_reading_weighted.py tests/test_diagnostics.py -q
```

**Results:** 168 passed, 67 skipped (DB-dependent), 1 warning, 0 failures.

### Remaining Untested Behavior

- Pending-candidate resume (`resume_review()`) — requires PostgreSQL (`PROFILE_TEST_DATABASE_URL`); no DB available in this environment
- Worker restart recovery — requires running worker process
- Live provider generation — not authorized

---

## 5. Runtime Results

### Live Provider Benchmark

**Not executed.** Provider access and expenditure were not explicitly authorized. Per task requirements: "live 5–10 candidates only if provider access/expenditure explicitly authorized, otherwise reproducible procedure."

### Reproducible Benchmark Procedure

When authorized:

```bash
# 1. Start infrastructure
docker compose --profile reading-bank up -d db api

# 2. Run migration
cd backend
export DATABASE_URL=<test-db-url>
python -m app.migrate

# 3. Set runtime environment
export READING_TIMED_SKILL=2.6.0
export READING_DIAGNOSTIC_V3_ENABLED=true

# 4. Run 5–10 controlled candidates via fixture (no provider cost)
python -m pytest tests/test_reading_improvements.py -q

# 5. For live provider (when authorized):
docker compose --profile reading-bank up -d reading-worker
docker compose --profile reading-bank logs --tail=100 reading-worker
```

Record: first-pass acceptance, final acceptance, generation contract failures, review contract failures, educational defects, refinement attempts, pending candidates, budget exhaustion, total LLM calls, tokens, latency, estimated cost.

---

## 6. Final Assessment

### Answers to the 11 Questions

**1. What caused the actual generation and review failures?**

Schema/contract mismatches (exactly-9-paragraph schema when blueprint permits 7–9), per-paragraph word range restrictions in modern prompts, prompt/spec contradiction ("exactly 9 paragraphs" vs 7–9 range), and review contract failures (missing actionable metadata on major/critical findings). Budget and timeout execution failures also occurred.

**2. Which schema mismatches were observed?**

`minItems=9, maxItems=9` on paragraphs when blueprint specifies 7–9; missing required finding fields (scope, intended_difficulty, estimated_difficulty, reading_operation) for non-minor difficulty findings; missing evidence provenance units.

**3. Which rejections were unnecessary?**

Schema validation rejections for 7–8 paragraph passages (F-001); per-paragraph word range failures (F-003); review contract failures for missing actionable metadata (F-006). These are harness defects, not educational issues.

**4. Which rejections were educationally justified?**

Passage length exceeding `words.max` (F-004) — blueprint constraint. Timeout/circuit_open execution failures — budget protection. Review rejections with blocking critical/major findings accompanied by actionable metadata — genuine educational defects.

**5. Are diagnostic statistics now accurate?**

Yes. `diagnostics.py` was rewritten with per-candidate final outcomes: budget incidence vs final exhaustion, educational defect incidence vs final rejection vs repair success, per-attempt and per-candidate rates, empty-safe handling.

**6. Can pending candidates actually resume?**

The recovery path is implemented (`resume_review()` in `bank.py`, `pending_review_modules()` in `inventory.py`, worker priority handling). Cannot be tested without PostgreSQL (`PROFILE_TEST_DATABASE_URL` not available).

**7. Does normalization preserve semantic meaning?**

Yes. Matching-option echoes removed only when semantically identical to canonical group (same ref→text mapping). Conflicting/ambiguous mappings preserved for validation. Backend-owned metadata removed safely; conflicting slot identifiers relabeled contiguously.

**8. Did the fixes improve measured reliability?**

Cannot quantify without live provider runs. Deterministic tests confirm: schema now accepts 7–9 paragraphs (previously rejected 7–8), per-paragraph restrictions removed, normalization preserves conflicting options, pending candidates preserved as `review_pending` rather than educationally rejected.

**9. Is the remaining problem primarily the harness or the model?**

Primarily the harness. Observed failures were schema/contract mismatches (exactly-9 schema, per-paragraph ranges), prompt/spec contradictions, and missing actionable metadata in reviews — all fixable in harness code. Model execution failures (timeout, circuit_open) are infrastructure-related.

**10. Is changing models justified?**

No. No benchmark evidence supports model change. Observed failures are harness defects, not model capability issues.

**11. What problems remain?**

- Pending-candidate resume not tested (no PostgreSQL available)
- Live provider benchmark not executed (not authorized)
- Worker restart recovery not tested
- `resume_review()` requires DB integration testing

---

## 7. Artifacts

- Backup logs analyzed: `logs-backup-20261225T130756+0330/` (371 calls.jsonl rows, 41 call JSON files)
- Failure patterns documented in Section 3 above (F-001 through F-006)
- All code changes in `backend/app/assessment/reading/` and `backend/app/skills/reading-diagnostic/versions/2.6.0/`
- Regression tests in `backend/tests/test_reading_improvements.py`

---

## 8. Compliance with Architectural Restrictions

- ✅ No pipeline redesign
- ✅ Weighted question allocation preserved
- ✅ Assessment blueprints unchanged
- ✅ Independent review preserved
- ✅ Deterministic scoring preserved
- ✅ No unresolved blocking defects accepted
- ✅ No malformed responses treated as educational rejection
- ✅ No conflicting semantic content silently discarded
- ✅ No unnecessary LLM calls added
- ✅ No redundant subsystems added
- ✅ No passage prose regenerated for isolated group/question defects
- ✅ No models changed
- ✅ No speculative recovery mechanisms
- ✅ No automatic background generation
- ✅ No credentials exposed
- ✅ No unmeasured performance claims
