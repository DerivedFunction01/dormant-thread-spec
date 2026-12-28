# Loop Design Record (Founding Draft)

Status: **DRAFT (Awaiting Owner Sign-Off Before Reactivation)**
Prepared: 2026-12-27
Repository: https://github.com/DerivedFunction01/dormant-thread-spec
Scaffold base commit: `b3024712ea300732421c349bee60c90591ab6d44`
Frozen baseline source SHA-256: `f39ed71e62c14f2834e7d75680279a7822626340e8f6b23b4cf4f23130d7039d`
Spec starter pin: commit `61bf957df2ddd4cb1ab54fe67df833b52f4303e1`, tree_sha256 `1a26c989c859e4c8c1541372347730c4d335e812e28faebb0f3fa35eb464e66f`

## Completed Founding Acts

1. Single-owner contract scaffold bootstrapped at `b3024712ea300732421c349bee60c90591ab6d44` with `README.md` and `gemini/tasks-descriptions.json` reconciled to `dormant-thread-spec` and cadence-free snake_case role keys.
2. Canonical typed `assets/` JSONs populated (`protagonist.json`, `classes.json`, `zones.json`, `seeds.json`, 4 dimension registers under `assets/dimensions/`, and 2 coverage grids under `assets/coverage/`).
3. All 13 subsystem lanes (A through M) populated under `docs/lanes/` with ADR-002 / D7 Prime Body drift scrubbed (5 targeted replacements).
4. All 6 vertical slices populated under `data/slices/`, 335 tickets migrated into `ledger/defects.jsonl` (status counts: {"closed-out-of-scope": 2, "closed-verified": 330, "implemented-unverified": 2, "open": 1}; track counts: {"bounded": 267, "iterative": 68}), and `graph/storyline_graph.json` seeded (62 nodes, 122 flags, 98 edges) with opening node `N-A1-01` cured per ADR-002 / D7.
5. `sim/dormant_thread_ssot.py` (v1.1.0), `sim/dt_sim_validator.py` (v3.8.0), and offline regression fixtures populated under `sim/` and `tests/`.
6. Read-only legacy evidence (`legacy_challenge_log.md`, `checkpoint_v0.1.md`, `checkpoint_v0.2.md`) placed in `archive/` per ADR-004.
7. `loop/config.json`, `loop/pin-manifest.json`, and `loop/schedule_inventory.md` populated with all 7 schedules kept PAUSED and 8 predecessors marked retired.

## Open Items Requiring Owner Sign-Off Before Reactivation

1. **Apply git bundle to GitHub `master`:** GitHub is pull-only for the agent; owner applies `dormant-thread-spec-populated-2026-12-27.bundle` to `DerivedFunction01/dormant-thread-spec` and confirms the pushed HEAD commit SHA.
2. **Founding gate & independent verifier sign-off:** Run `checklists/founding-gate.md` against the pushed commit; no automated round runs before the gate closes.
3. **Open ledger tickets inherited from freeze:** Verify the remaining non-closed tickets in `ledger/defects.jsonl` (`open`: 1, `implemented-unverified`: 2, `reopened`: 0).
4. **Cut over Drive core payload:** Review and promote staged `dormant-thread-core-payload.v4-repo-backed.draft.json` before reactivating any schedule.
5. **Confirm deadline authority & reactivation:** Confirm whether the predecessor hard stop or a fresh run window governs before resuming the 7 PAUSED schedules.

## Operating Model Decision: Repo-Only + Standalone Git Bundle (2026-12-27)

Dormant Thread adopts a strict repo-only plus standalone git bundle operating model, matching the checkpoint discipline used by EAF checkpoints and Fiesta derivatives.

* Canonical state location: Every contract, schema, asset JSON, subsystem lane, vertical slice, graph export, validator, and open defect row lives inside this repository (`dormant-thread-spec`).
* Transport format: Automated runs commit locally on `master` (pull-only remote, no `git push`) and export a verified standalone `.bundle` paired with a `.sha256` sidecar for owner review and GitHub application.
* Zero loose Drive Doc runtime dependencies: Active repository modules, validators, slices, and loop definitions must never rely on loose Google Drive documents or external doc IDs at runtime.
* Rationale: Earlier split-brain Drive documents, restated prose literals, narrow regex validators checking only co-occurring keyword pairs, and uncomputed legacy logs caused locked rulings (such as ADR-002 bipedal humanoid Prime Body) to be forgotten or silently contradicted.
* Pre-reset evidence: Historical pre-repo materials are sealed outside the active working state in the immutable archive `dormant-thread-repo-freeze-2026-12-27.zip` (SHA-256 `f39ed71e62c14f2834e7d75680279a7822626340e8f6b23b4cf4f23130d7039d`), and the live defect ledger restarts from sequence 1 as documented in `ledger/FOUNDING-BASELINE-2026-12-27.md`.
