# Reading Diagnostic Skill

This bundle specifies generation, blind review and refinement for English and French reading modules. The follow-up application integration will consume it using the [runtime loader contract](references/runtime-loader-contract.md).

## Installation

The bundle ships as files under `backend/app/skills/reading-diagnostic/`. A checkout that includes this directory already has the bundle installed. Keep the whole directory together so the loader can resolve its instructions, blueprints, references, and examples. Installing the files makes them available to the backend. The application still needs the loader described in the [runtime contract](references/runtime-loader-contract.md) to use them for diagnostics.

### Copy into an existing backend checkout

Run this from the root of the checkout that contains the bundle. Set `target_backend` to the destination checkout's `backend` directory. The command stops if the bundle already exists there.

```sh
target_backend='/absolute/path/to/target/checkout/backend'
bundle_source='backend/app/skills/reading-diagnostic'
bundle_target="$target_backend/app/skills/reading-diagnostic"

test -f "$bundle_source/SKILL.md" &&
  test -d "$target_backend/app" &&
  test ! -e "$bundle_target" &&
  test ! -L "$bundle_target" &&
  mkdir -p "$target_backend/app/skills" &&
  cp -R "$bundle_source" "$bundle_target" &&
  diff -r "$bundle_source" "$bundle_target" &&
  cat "$bundle_target/VERSION"
```

For a container build, run `docker compose build api` from the destination repository root. The backend Dockerfile copies the bundle into `/srv/app/skills/reading-diagnostic/`. When the checkout includes the skill tests, use [offline validation](#offline-validation) to check the installed bundle.

## Ownership and versions

| Resource | Owns |
| --- | --- |
| [SKILL.md](SKILL.md) and [VERSION](VERSION) | Shared model behavior and skill version |
| [Generate](instructions/generate-module.md), [review](instructions/review-module.md) and [refine](instructions/refine-module.md) | Operation-specific behavior |
| [Screening](blueprints/screening.yaml), [A1](blueprints/A1.yaml), [A2](blueprints/A2.yaml), [B1](blueprints/B1.yaml), [B2](blueprints/B2.yaml), [C1](blueprints/C1.yaml) and [C2](blueprints/C2.yaml) | Per-version passage and scoring-unit allocations, bounds and content targets |
| [Competencies](references/competencies.yaml) | Versioned application reading taxonomy |
| [Question types](references/question-types.md) and [item writing](references/item-writing-rules.md) | Family semantics, evidence and normalization |
| [Runtime contract](references/runtime-loader-contract.md) | Loading, version traceability and model request boundaries. Application Pydantic models will own the runtime schema. |
| [Source register](references/source-register.md) | Primary educational references and application design decisions |

Version the skill, each blueprint, competency taxonomy and application output contracts independently. A change to a versioned blueprint or the taxonomy requires a new version of that resource. Bump the bundle version for changes to the runtime contents it delivers.

## Examples

The English B1 and French A2 examples each have public passages and items in a standalone JSON file. Their private companion files carry frozen answers, evidence and fixture metadata. [Advanced item excerpts](examples/valid/advanced-items.md) illustrate stance, argument and synthesis in smaller units. [Invalid examples](examples/invalid/cases.yaml) apply isolated mutations or use synthetic content, with an expected detection layer and reason for each failure.

## Offline validation

From `backend`, using the project development environment:

```sh
env -u OPENAI_API_KEY python -m pytest -q tests/test_reading_skill.py
```

The pytest checks validate the bundle, blueprint feasibility, public and private examples, and deterministic generation, loader and normalization cases. Review and refinement fixtures supply mock outputs or mutations. Adversarial fixtures preserve injection strings as dynamic data and specify expected behavior for future runtime evaluation. Model-dependent quality judgments are recorded as fixture expectations. They require separate model evaluation and expert review.

The YAML files in `evals/` are reusable data for the follow-up integration. Generation cases replace or remove a value at a JSON-like path in a candidate built from the two example files. Review tests pair a public unit with a mock blind result or quality finding. Refinement applies explicit edits to an invalid candidate and checks the named invariants. Loader cases exercise the selected assets and deliberate failures. Normalization cases check frozen-answer comparison on original strings.

## Implementation report

Verified GitHub's default branch `master` and its HEAD `62c53d746ef9cfae0ddd4274b5987a30960e1590` through the repository connector. The local checkout and `origin/master` matched. Direct Git remote lookup could not resolve the host. [Verified commit](https://github.com/AryanBL/Language-Learning-App/commit/62c53d746ef9cfae0ddd4274b5987a30960e1590)

At that commit, FastAPI uses Pydantic for private assessment contracts and Psycopg for PostgreSQL. The backend targets Python 3.12 and the local environment used 3.12.3, Pydantic 2.14.4, HTTPX 0.28.1 and pytest 8.3.5. The provider sends Chat Completions directly through HTTPX. There is no OpenAI SDK dependency. `backend/app/assessment/provider.py` has the shared `diagnostic-2` system prompt and a separate listening review prompt. Its reading provider returns a private English or French `Reading` item with one passage, four choices, a zero-based key, and a verbatim anchor. The current backend starts at B1 and routes a maximum of five tasks, stepping up after a correct response and down after an incorrect one, within A1–C2. The existing pytest suite uses synthetic provider outputs, mocked HTTP transport and isolated PostgreSQL schemas for integration tests.

Changes comprise this skill directory and `backend/tests/test_reading_skill.py`. The bundle uses the proposed directory layout, YAML blueprints and eval cases, and separate JSON public and private example files. Front matter stores the version in the skill validator's supported `metadata.version` field. The plan for production loading and schemas is documented in the runtime contract.

- The supplied `quick_validate.py` accepted the skill.
- `python -m ruff check .` passed from `backend`. Ruff's format check passed for `tests/test_reading_skill.py`.
- `env -u OPENAI_API_KEY python -m pytest --noconftest -q tests/test_reading_skill.py` passed all 76 checks. The backend suite with its standard conftest reported 114 passed and 19 skipped with `env -u OPENAI_API_KEY PYTHONPATH=<temporary-overlay> python -m pytest -q`. The overlay provided system `idna` for the local virtual environment's missing module. The skipped tests require a configured PostgreSQL test database.
- An independent offline blind pass solved all 16 example units. The examples were revised for cross-item cues, extractive ambiguity and contextual vocabulary, then blind-reviewed again. This is editorial review of examples. Model behavior and psychometric performance require separate evaluation.

The passage lengths and complexity, competency group minima, family mix and extractive word limits are proposed educational decisions for approval and piloting in both languages. The two shorter screening passages supply routing evidence only. The future application must decide how to use that evidence. Punctuation stripping is disabled in the initial blueprints. Frozen answer variants and case folding should be checked for linguistic fairness before learner use.
