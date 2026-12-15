# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Learners studying English or French on their own: an independent, self-directed learner who registers, verifies by email, and returns to run a diagnostic and keep up daily practice without an instructor in the loop. (Confirmed; secondary audiences such as teachers or reviewers are not established.)

## Product Purpose

Lingo Current gives verified learners reading, writing and listening diagnostics, a provisional CEFR placement, and a saved roadmap with daily practice. English and French are both learning and support languages, and the interface can be set to English or Persian independently of the pair being learned. Success means a learner can start or resume the right task, see evidence behind their placement, and never lose work across a refresh, sign-out or failed request.

## Positioning

Placement and practice come from the learner's own assessment evidence: three-skill diagnostics produce saved evidence, that evidence becomes a provisional CEFR placement, and the same evidence drives a roadmap whose next task is always named. Neighboring apps that show a level without the underlying evidence, or a roadmap without the diagnostic behind it, cannot copy that chain.

## Operating Context

- Local development runs PostgreSQL 16, Mailpit and a FastAPI backend through Docker Compose, with a Next.js frontend on port 3000; settings live in the root `.env`.
- Learner workflow: register → open the verification email (Mailpit at :8025) → sign in → choose interface, learning and support languages → run or resume a three-skill diagnostic → close or archive it → generate a roadmap → choose a milestone or the recommended activity → daily practice.
- Text providers and models are configured per feature (Reading V2 generation, review and refinement); an unconfigured provider must stay a recoverable failure. Server-only realtime speech uses a separate audio provider and a private audio volume.
- Work is planned and reported in sprints; docs, acceptance matrices, API/OpenAPI snapshots and provider contracts are the working record of the product.

## Capabilities and Constraints

- Diagnostics: reading, writing and listening, as a three-skill diagnostic or as standalone skill diagnostics; retry keeps the submitted response; saved diagnostics and practice reopen after refresh or re-sign-in.
- Placement: provisional CEFR placement plus a versioned report, roadmap and daily practice grants.
- Languages: English and French as learning and support languages, including identical pairs; English and Persian interface settings stay independent of the selected pair; English and French exercises carry their own direction and language inside a Persian RTL interface.
- Accessibility and theming are part of the product: right-to-left Persian layout, dark mode that follows the device preference and remembers an explicit choice, and correct diacritics, ligatures, guillemets, Persian joining and half-spaces.
- Fixture mode (synthetic tasks, eSpeak NG recordings) is for local demonstration only; production settings reject it, and every fixture attempt identifies its source.
- Explicitly undecided: the live private release stays blocked on authorized English and French provider checks and representative rubric calibration; the educational accuracy of the estimates is not yet verified. No real testimonials, pricing or deployment claims exist.

## Brand Commitments

The name is **Lingo Current**. The existing visual identity must be preserved: the green notebook look — paper, charcoal-green text, spruce actions, forest report surfaces and the citron band marker (tokens in `DESIGN.md` and `frontend/app/tokens.css`). No other voice, personality or asset constraint was confirmed. Sample assessment content stays confined to the public preview.

## Evidence on Hand

- `README.md` (product and run instructions), `DESIGN.md` (visual authority with tokens), `ER_Diagram.md`, `docs/sprint01-final/` (technical report, API, OpenAPI, data dictionary, acceptance, security), `First Sprint Docs/` backlog and use cases.
- A working `frontend/` (Next.js) and `backend/` (FastAPI) with tests, plus fixture-based verification and browser verification scripts.
- An interactive sample assessment report on the public landing page as real sample content.
- Absent, so do not fabricate: real learner testimonials, press, pricing, production provider verification, and confirmed deployment targets.

## Product Principles

1. Evidence before claims: every placement and every recommended task traces back to saved diagnostic evidence.
2. The next action is always visible: a learner never has to wonder what to do next.
3. Save and resume: refreshes, sign-outs, retries and failures never cost the learner their work.
4. Say what is uncertain: fixture data and unverified estimates are labelled, and production refuses fixture mode.
5. Languages stay independent: learning language, support language and interface language are separate choices.

## Accessibility & Inclusion

Right-to-left Persian interface with correctly directed English and French exercises inside it; dark mode from device preference with a remembered explicit choice; correct rendering of French diacritics, ligatures and guillemets, and Persian joining, half-spaces and digits; long passages set in a moderate reading measure. (Established by `DESIGN.md` and the implementation, not yet confirmed against a named standard.)
