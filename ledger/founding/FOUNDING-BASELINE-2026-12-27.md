# Founding Baseline (2026-12-27)

## Operating Model: Repo-Only + Standalone Git Bundle

Dormant Thread operates on a strict repo-only plus standalone git bundle model, matching the frozen checkpoint discipline used by EAF checkpoints and Fiesta derivatives.

* Source of truth: All canonical schemas, asset JSONs, subsystem lanes, vertical slices, graph exports, simulation modules, validators, and the defect ledger live inside this repository (`dormant-thread-spec`, branch `master`).
* Delivery transport: Local commits are exported as verified standalone `.bundle` files paired with `.sha256` sidecars so the owner and external GitHub side can inspect and apply commits directly without push credentials.
* Zero Drive runtime dependency: No code, validator, slice, lane, or loop contract in the active repository may depend on loose Google Drive documents at runtime.
* Why this reset happened: Earlier split-brain Drive docs, restated prose literals, narrow regex validators that checked only single co-occurring keywords, and uncomputed legacy logs caused locked rulings (such as ADR-002 Prime Body bipedal humanoid) to be forgotten or silently contradicted across documents.

## Immutable Pre-Reset Reference Archive

* Archive file: `dormant-thread-repo-freeze-2026-12-27.zip`
* Archive SHA-256: `f39ed71e62c14f2834e7d75680279a7822626340e8f6b23b4cf4f23130d7039d`
* Role: Read-only historical evidence from the pre-repo era. None of its 335 historical defect rows (332 `legacy_unattributed`) are carried forward into the live defect ledger.

## Locked Present State (Verified on Reset)

* Protagonist chassis (ADR-002 / D7): Prime Body is a bipedal humanoid with two articulated arms. Dry mass is `33.8 kg` unshielded and `37.86 kg` shielded (`+12%` Faraday enclosure). Payload envelope is `8.0 kg` continuous safe and `14.0 kg` burst overload. Quadruped frames exist solely as auxiliary bots, drones, fauna, or superseded historical context.
* Communication ladder: `comm_stage` is an integer enum from `0` to `3` (cured from the `0 to 4` typo in `LANE-K`).
* Act 1 compute origin default: `mana_compute_origin` defaults to `UNSET_ACT1` (cured from bare `UNSET` across `LANE-K`, `LANE-E`, and `graph/storyline_graph.json`).
* SSOT module ownership: All slice references to the superseded external SSOT Drive document ID were replaced with the repo-local module `sim/dormant_thread_ssot.py` (v1.1.0).
* Validator tightening: `sim/dt_sim_validator.py` D7 Prime Body check (`GM_P6_QUADRUPED_PLAYER`) now fails on standalone or implied Prime Body `quadruped`, `spot-class`, or `spot scout` regressions even when the word `player` is absent, unless the text explicitly scopes the term to an auxiliary bot, drone, fauna, or predecessor context.
* Formatting hygiene: Pipe-delimited tables were converted to pipe-free bullet records in `docs/lanes/LANE-B-RUNE-MAGIC-SPEC.md`, and all new founding docs contain zero banned separators.

## Live Zero-Start Defect Ledger

`ledger/defects.jsonl` starts cleanly at sequence `1` with 14 live, cleanly attributed open items and zero `legacy_unattributed` entries:

* Open gameplay and invariant seams (seq 1 to 5): `SEAM-S01-MACH-01` (P0), `SEAM-S01-XL-02` (P0), `SEAM-S01-XL-03` (P0), `SEAM-S02-S06-INV-L3` (P1), `SEAM-S03-INV-S5` (P1).
* Non-closed tracked items (seq 6 to 8): `DT-REQ-10` (P1, open), `DT-PROG-08` (P3, implemented_unverified), `DT-REQ-09` (P3, implemented_unverified).
* Founding contract, detector, rehearsal, and governance items (seq 9 to 14): `FOUND-SKILLS-06` (P1), `FOUND-DET-F11` (P1), `FOUND-DET-F12` (P1), `FOUND-REHEARSAL-07` (P1), `FOUND-CODEOWNERS-GEN` (P2), `FOUND-OWNER-SIGNOFF` (P1).

## Governance Status

* GitHub remains pull-only (no `git push` from automated runs).
* All 7 Dormant Thread schedules remain `STATUS_PAUSED` pending owner sign-off on `checklists/founding-gate.md`.
