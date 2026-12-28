# Reconciliation Summary (2026-12-28)

## Lineage

* Common ancestor: `b302471` (54 files)
* Remote base (`origin/master`): `9886937` (181 files; ADR-007 canonical layout, skills, gate machinery, codegen, fixtures)
* Clean baseline bundle: `c98faf8` (parent `1d08eb1`, 103 files; lanes A to M, slices 01 to 06, storyline graph, SSOT, simulator validator, drift cures, 14-row defect ledger)
* Reconciled local commit: single fusion commit on local `master` built from `9886937` as structural base with `c98faf8` layered on top (no `git push`)

## Kept From Remote (`9886937`)

* `docs/decisions/ADR-007-canonical-layout.md`
* All 15 skill directories under `skills/` (9 vendored pin snapshots and 6 authored local skills), `skills/SKILLS-REGISTER.md`, and `loop/pin-manifest.json`
* `tools/gate/check.py`, `tools/repo_graph.py`, `tools/manifest.json`, `graph/repo_graph.json`, `graph/validate_graph.py`
* `ledger/ledger.py` and `ledger/STATUS.md` (updated to accept both `state` and `status` keys, then regenerated from the 14-row ledger)
* `assets/constants.json`, `data/schemas/constants.schema.json`, `sim/constants.py`
* `assets/coverage/*.json` and `assets/dimensions/*.json`
* `tests/fixtures/` (4 fixtures) and `tests/test_gate.py`
* Non-empty instance declarations: `docs/instances/autonomous_improvement_loop.json` and `docs/instances/regression_cases.json` (4 zero-byte placeholder files noted below)

## Kept From Clean Baseline (`c98faf8`)

* All 13 lane specs: `docs/lanes/LANE-A` through `LANE-M`
* All 6 vertical slices: `data/slices/slice_01` through `slice_06` (remote's stale misplaced `data/slice_01_act1_opening.json` was removed)
* `graph/storyline_graph.json` and `assets/zones.json`
* `sim/dormant_thread_ssot.py` and `sim/dt_sim_validator.py`
* `ledger/defects.jsonl` (14 live, cleanly attributed open items, seq 1 to 14, zero `legacy_unattributed`) and `ledger/founding/FOUNDING-BASELINE-2026-12-27.md`
* `loop/config.json`, `loop/design_record.md`, `loop/schedule_inventory.md`
* `tests/gm_kit_regression_fixture_r2.json`, `tests/regression_cases_offline.json`, `tests/live_lanes_manifest_2026-12-27_r24.json`

## Conflicts Resolved and Manual Merges

* `assets/protagonist.json`: Kept baseline full specs (`33.8 kg` unshielded, `37.86 kg` shielded, `564 Wh`, `12.5 W`, `auxiliary_quadruped_allowed`, 5 `superseded_pairs`) and merged remote's `height_m: 1.72` and `degrees_of_freedom_per_arm: 6`.
* `assets/classes.json`: Kept all 25 remote classes and added missing baseline classes `protagonist` and `vertical_slices` (27 classes total, sorted by `class_id`).
* `tools/gate/check.py` (`check_l03s`): Replaced narrow Prime Body regexes with the tightened aux-scoped D7 check from `sim/dt_sim_validator.py` (flags standalone or implied `quadruped`, `spot-class`, `spot scout`, `spot prime` unless scoped to auxiliary bot, drone, fauna, or predecessor context).
* `ledger/ledger.py`: Extended `tally_rows` to accept `state` or `status` and `finding_class` or `type`, keeping the 14 baseline defect rows intact.
* `tools/repo_graph.py`: Extended `canonical_files` to include `docs/lanes/LANE-*.md`, `data/slices/slice_*.json`, `graph/storyline_graph.json`, `sim/dormant_thread_ssot.py`, and `sim/dt_sim_validator.py`, then regenerated `graph/repo_graph.json` and root `CODEOWNERS`.
* `checklists/drift-checks.md` and `checklists/founding-gate.md`: Kept remote base plus baseline `DRIFT-*` class mappings and updated honest status (`FOUND-SKILLS-06` and `FOUND-CODEOWNERS-GEN` now met by remote base; `FOUND-DET-F11` and `FOUND-DET-F12` remain pending).
* Google Drive ID and URL scrub: Removed all 5 `docs.google.com` URLs and all 564 Drive-ID-like tokens across 25 active repo files (replaced with neutral `repo-local-reference` and `retired-drive-doc` markers). Verified 0 remaining Drive URLs and 0 remaining Drive-ID-like tokens.

## Live Validation Results

* JSON and JSONL syntax across repository: PASS (0 invalid files).
* Drive URL and Drive ID static scan: PASS (0 URLs, 0 Drive-ID-like tokens).
* `tools/repo_graph.py`: PASS (regenerated `graph/repo_graph.json` and `CODEOWNERS`; fingerprint `908d6c287eb0744e15dfeb3898cfd79f7865c9c17f285e28bc9abbf0a2e9aed4`).
* `ledger/ledger.py status`: PASS (regenerated `ledger/STATUS.md` for 14 rows; fingerprint `4d02cfc965f21e8a9b98540792454c5ed35f6bf78891bedf45d02bfbd2a8e03d`).
* `sim/dormant_thread_ssot.py`: PASS (schema `1.1.0`, `UNSET_ACT1` default, `comm_stage` `0 to 3`).
* `sim/dt_sim_validator.py --gm-kit-check tests/gm_kit_regression_fixture_r2.json`: PASS (0 errors, 0 warnings).
* `sim/dt_sim_validator.py --regression-set tests/regression_cases_offline.json`: 6/11 PASS, 5 FAIL (all 6 slice assertions PASS; the 5 failed cases reference `archive/board_snapshot.json`, `tests/autonomous_improvement_loop.json`, and `tests/pillar_breadth_audit.json`, which were not ported from the pre-reset layout or moved to `docs/instances/`).
* `graph/validate_graph.py`: `declared_absent` (looks for `graph/storyline.json`, while the reconciled storyline graph lives at `graph/storyline_graph.json`).
* `tools/gate/check.py`: 87 blocking findings surfaced for reviewer follow-up:
  * `L-03S`: 4 hits (1 intentional `tests/fixtures/drift_lane_fixture.md` plus 3 lines in `LANE-A:1192`, `LANE-C:255`, and `LANE-F:459` containing override header wording or unscoped `Spot-class` mentions).
  * `L-11`: 67 `SEED-*` references across lanes, slices, storyline graph, and instances not yet registered in `assets/seeds.json`.
  * `L-16S`: 3 hits (`assets/dimensions/first_contact.json`, `assets/dimensions/settlements.json`, and intentional `tests/fixtures/dimension_challenge_fixture.json`).
  * `L-24`: 13 false-positive hits in `LANE-B` where bold-label bullets (`l:\*\*`, `e:\*\*`) match the Windows drive-path regex.

## Remaining Before Unpausing the 7 Schedules

All 7 Dormant Thread schedules remain strictly PAUSED pending reviewer and owner sign-off. Before unpausing:

1. Reconcile the 67 `L-11` missing `SEED-*` references in `assets/seeds.json` or retire legacy seed tags.
2. Review the 3 real `L-03S` hits in `LANE-A:1192`, `LANE-C:255`, and `LANE-F:459` (add explicit auxiliary scope or reword override header).
3. Populate or remove the 4 zero-byte placeholder files under `docs/instances/` (`adversarial_challenger.json`, `correction_loop.json`, `pillar_breadth_audit.json`, `spec_governance_and_hygiene.json`).
4. Align `graph/validate_graph.py` to read `graph/storyline_graph.json` (or alias cleanly) and update `tests/regression_cases_offline.json` paths for the 5 missing pre-reset assertion files.
5. Fix the `L-24` regex in `tools/gate/check.py` so escaped bold-label bullets (`l:\*\*`) do not trigger absolute-path findings.
6. Implement automated `F11` and `F12` detectors (`FOUND-DET-F11`, `FOUND-DET-F12`).
7. Add challenge records for `assets/dimensions/first_contact.json` and `assets/dimensions/settlements.json` (`L-16S`).
8. Record founding rehearsal sign-off (`FOUND-REHEARSAL-07`) and explicit owner approval (`FOUND-OWNER-SIGNOFF`).
