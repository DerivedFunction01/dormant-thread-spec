# Regression Set Constitution (BEGIN-01)

- Status: `IMPLEMENTED_UNVERIFIED`
- Producer session: `producer-2026-12-28-pass3`
- Verifier session: pending independent session (`verifier_session_id != producer_session_id`)
- Custodian role: `verifier` (`tasks/verifier/TASK.md`; distinct from all producer roles)

## Authoritative Sources

- Owner correction register (whole history): `archive/CHALLENGE-LOG.md`
- Replay regression cases: `tests/regression_cases_offline.json`
- GM-kit regression fixture: `tests/gm_kit_regression_fixture_r2.json`
- Intentional drift fixtures: `tests/fixtures/drift_lane_fixture.md`, `tests/fixtures/dimension_challenge_fixture.json`
- Frozen verifier calibration set: `tests/verifier_calibration_set.json`
- Replayable founding-gate probes: `tools/rehearsal_probes.py`

## Historical Correction Category Mapping (from `archive/CHALLENGE-LOG.md`)

| Historical Category / Reference | Hits in `CHALLENGE-LOG.md` | Mapped Executable Check or Ledger Enforcement |
| :--- | :--- | :--- |
| Prime Body / superseded `quadruped` term | `30` (`Prime Body`), `1` (`quadruped`) | `tools/gate/check.py` (`L-03S` on `docs/lanes/` and `tests/fixtures/drift_lane_fixture.md`) |
| `comm_stage` range and constant parity (`DRIFT-CONST-MISMATCH`) | `6` (`comm_stage`), `12` (`DRIFT-`) | `sim/dormant_thread_ssot.py` and `sim/dt_sim_validator.py --gm-kit-check tests/gm_kit_regression_fixture_r2.json` |
| `mana_compute` origin defaults | `9` (`mana_compute`) | `sim/dormant_thread_ssot.py` (`mana_compute_origin_default: UNSET_ACT1`) |
| Seed reference and gap audit traceability (seed-gap audit rows) | `453` (`seed`) | `tools/gate/check.py` (`L-11` against `assets/seeds.json`) and `tools/rehearsal_probes.py seed-draw` |
| Dimension register challenge currency | `1` (`dimension`) | `tools/gate/check.py` (`L-16S` on `assets/dimensions/*.json` and `tests/fixtures/dimension_challenge_fixture.json`) |
| Storyline node graph edges and flags | `158` (`storyline`) | `graph/validate_graph.py` (`graph/storyline.json`) |
| Ledger tally, deduplication, and repeat-closed checks | `115` (`ledger`) | `ledger/ledger.py` (`propose` / `integrate`) and `tools/rehearsal_probes.py repeat-probe` |
| Shallow zero-decision and zero-yield passes | Process rule (`anti_no_op_escalation`) | `tools/rehearsal_probes.py depth-gate` and `tools/rehearsal_probes.py shallow-probe` |

## Custody and Separation Rules

1. The `verifier` role is the sole custodian authorized to add, freeze, or retire entries in the regression constitution and calibration set.
2. No producer role (`manager`, `narrative`, `systems`, `world_merger`, `playthrough`, `sim_harness`) may weaken, remove, or re-label a regression case or calibration probe.
3. Every owner correction recorded in `archive/CHALLENGE-LOG.md` maps to either an executable check above or an explicit documented gap charged in `ledger/defects.jsonl`.
4. Passing the frozen calibration set is a prerequisite for any verifier session claiming independent sign-off on a candidate bundle.

## Sign-Off Required

- Independent verifier session must inspect the mapping against `archive/CHALLENGE-LOG.md` and record its `verifier_session_id` before closing `BEGIN-01` in `checklists/founding-gate.md`.
- Owner sign-off is required before unpausing the 7 Dormant Thread schedules.
