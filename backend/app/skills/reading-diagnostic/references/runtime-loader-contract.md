# Runtime loader contract

The loader selects the skill version, operation, language and blueprint. It loads the shared educational references, the applicable language guide and compact examples for the chosen operation. Generation examples are selected by enabled families. The authored English B1 and French A2 public examples remain bank duplicate references. Complete example passages and private example keys stay outside the active model requests. Provenance records the logical paths and exact bytes used for each operation hash.

## Stocking workflow

1. Python selects two ordered passage slots and eight question slots using the existing blueprint allocation logic.
2. The generator returns a typed draft. The assembler resolves local references, preserves passage text, computes word counts and exact excerpt offsets, and attaches the authoritative IDs, metadata and fixed labels.
3. The canonical validators run. The independent reviewer receives the public projection with the item and passage references needed to solve the questions, alongside the skill and blueprint. In one response the reviewer solves or marks each item unsolved and supplies quality findings.
4. Python assembles and persists the canonical blind review before comparing it with the generator's key. Existing educational, duplicate and compatibility checks govern acceptance.
5. The refiner receives only a typed previous draft, permitted scope, sanitized defects and relevant blind findings. A replacement keeps everything outside scope identical. Python reuses IDs for identical public objects and rewires affected dependencies when IDs change.

## Contract and compatibility boundaries

The generation, review and refinement draft schemas have an independent draft version. The canonical candidate, module, key and review contracts retain their existing versions. Canonical span offsets are half-open Unicode code point offsets into the exact paragraph. Review evidence is chosen independently even when Python can resolve it exactly.

Skill 1.0.0 remains loadable from its archived resources. Existing attempts use their stored versions, frozen definitions and operation hashes. New stocks and attempts use the active skill release. A new review or prompt release has a distinct compatibility pin even when educational definitions and the scoring implementation are identical.

Passage lengths, competency definitions, evidence minima and family limits come from the versioned educational assets. For NOT_GIVEN, search all paragraphs in order and explain both absences. For synthesis, retain separated excerpts. Raw model responses, private keys and live credentials belong outside operational logs.
