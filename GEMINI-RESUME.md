# Gemini resume handoff

This file is for the Gemini side, when the owner reactivates the loop. It states where the truth now lives and what the Gemini side's tasks should say. It is a contract document: it carries no loop content of its own.

## Source of truth

The local repo (this tree) is the source of truth for the loop's contracts, canonical data, registers, and storyline graph. It lives at https://github.com/DerivedFunction01/dormant-thread-spec (owner-provided).

- Contracts: `docs/` (organization, canonical form, lifecycle, expansion, loop definition, schema evolution, generation and lint), `checklists/`, `enums/vocabularies.json`, `roles/schedule-roles.md`.
- Canonical data: `assets/` under `data/schemas/`. Prose references canonical values by sentinel and never restates them.
- The loop does not resume on the old Drive state. Reactivation is a fresh decision by the owner, recorded as such. The old schedules' recorded state is separate facts, each with its source: owner-paused 2026-12-27 (the owner's pause); export status still ACTIVE in Drive (the Drive export); hard stop 2026-12-28T20:38:00-05:00 (the deadline doc).

## Task descriptions

`gemini/tasks-descriptions.json`, in the `gemini/` directory, carries the corrected description for each schedule role declared in `roles/schedule-roles.md`, in the tasks system's role-keyed form, ready to apply to the payload. Each description points at the repo contracts instead of restating them, names the role's read and write sets from `roles/schedule-roles.md`, and drops every superseded Drive pointer. Applying it is a Gemini-side act on the owner's instruction; the descriptions here are the corrected text, not a claim that they have been applied.

## Drive, after the repo owns the lifecycle

Drive stops being a second source. What remains there mimics the derivatives folder's working shape:

- Bundles travel as zips with `.sha256` sidecars (the freeze and starter-kit form already in use), never as loose working files.
- Gemini's outputs land in these Drive folders only: `verdicts/` (verification verdicts), `logs/` (round and run logs), `inbox/` (material waiting for the repo side to ingest). Nothing in those folders is a source of truth; the repo ingests from `inbox/` and the rest is evidence.
- Every other Drive artefact of the old tree reduces to a pointer: a small doc naming the repo path that owns the fact now. Pointers are generated from the repo, not maintained by hand.
- The tasks payload on Drive stays, because Gemini's tasks read from it so the owner can see them; its descriptions are the corrected ones above, and its shared pointers resolve into the repo wherever the tasks system allows a link instead of a copy.

## Resume order

1. Owner provides the repo link; it is recorded in this file and in the payload's shared pointers.
2. Task descriptions are replaced from `gemini/tasks-descriptions.json`.
3. The founding gate (`checklists/founding-gate.md`) is run; the loop's design record is written; no round runs before both close.
4. Schedules are reactivated by the owner's fresh decision, at the cadences declared in loop config, not the cadences in any old export.
