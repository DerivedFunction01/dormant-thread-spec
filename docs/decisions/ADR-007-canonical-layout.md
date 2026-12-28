# ADR-007: The repo follows the spec starter's canonical layout

## Decision

This repo's structure follows the canonical layout of the spec-driven-starter as the spec-synced repos carry it, wherever that layout governs a surface. Skills stand at `skills/<name>/`, flat under the skill root, each with its `SKILL.md`, `skill.yaml`, and companion files, imported byte-identical at the pin or authored locally in the same form. Instance extension declarations stand at `docs/instances/`. Gate machinery stands under `tools/gate/`.

Recorded local deltas, each naming the canonical form it departs from:

- The gate runner is a Python program at `tools/gate/check.py`. The canonical gate is a JavaScript runner at `tools/gate/check.mjs` with JavaScript scanners, built for served web surfaces. This repo's machinery is Python throughout (the sim, the ledger tool), and its checks are JSON, schema, and prose checks over data and documents, so the runner's language follows the repo's machinery while its placement follows the canonical form.
- The `loop/` directory has no canonical counterpart. It holds this loop's own operational surfaces: loop config, the pin manifest, schedule records, the round ledger, and the design record.
- The canonical data homes (`assets/`, `graph/`, `ledger/`, `sim/`, `data/`) are loop-specific surfaces the canonical layout does not govern. Their organization stands in `docs/organization.md`.
- Imported skills stand flat at `skills/<name>/`; the starter's own tree groups most skills under category directories. The flat form is the form the sync registry delivers to target repos (skill root `skills`, category dropped), so this follows the canonical delivered form, not the starter's internal grouping.

## Basis

Owner direction of 2026-12-27: build under the canonical spec layout the other spec-synced repos have, wherever possible, rather than the scaffold's invented arrangement (which had placed vendored skills under `loop/skills/`). The scaffold's `loop/skills/` placement is retired by this act; the skills were moved, byte-identical, and the move is verified by hash in the pin manifest.

## Consequences

This record supersedes ADR-005 in the part where the scaffold's layout governs over layout forms the synced repos share, and supersedes the vendoring statement in ADR-006 in one respect: the local skills are authored in this repo at `skills/<name>/`, not vendored starter snapshots, and they carry no pin hashes. ADR-005 and ADR-006 otherwise stand. Any future surface the canonical layout governs is placed in its canonical form first; a new local form requires a delta record in this style before it lands.
