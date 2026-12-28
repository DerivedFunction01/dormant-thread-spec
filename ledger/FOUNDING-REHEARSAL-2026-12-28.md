# Founding Two-Worker Parallel Conflict Rehearsal (2026-12-28)

Scope: local dry-run rehearsal verifying content-addressed worker proposals (`ledger/ledger.py propose`), single-integrator monotonic `seq` allocation (`ledger/ledger.py integrate`), and replayable founding-gate probes (`tools/rehearsal_probes.py`). No remote push occurred and no temporary rehearsal branches or worktrees remain.

## Two-Worker Parallel Conflict Rehearsal

- Base snapshot: local working tree staged from commit `28cdb64` plus hardened transport edits, committed in an isolated temp clone (`/tmp/dt_rehearsal/repo`).
- Starting ledger row count: `174` rows in `ledger/defects.jsonl`.
- Worker A emitted `WT-240657971b77` (`integration_state: "pending_integration"`, no `seq`); Worker B emitted `WT-67b212979169` (`integration_state: "pending_integration"`, no `seq`); `ext-origin` added a non-conflicting upstream line to `README.md`.
- Integrator merged `ext-origin` and ran `ledger/ledger.py --ledger ledger/defects.jsonl integrate`:
  - `worker_a.jsonl`: `added: 1, new_max_seq: 15, skipped_duplicates: 0`
  - `worker_b.jsonl`: `added: 1, new_max_seq: 16, skipped_duplicates: 0`
  - Re-run of `worker_a.jsonl` (idempotency check): `added: 0, new_max_seq: 16, skipped_duplicates: 1`
- Final ledger row count: `176` (`174 + 2`, zero lost edits, zero duplicate IDs, monotonic `seq` `15`, `16`).
- Real `ledger/defects.jsonl` on local `master` remains at `174` rows with no dummy rehearsal tickets committed.

## Replayable Founding Rehearsal Fixtures (FOUND-REHEARSAL-07, IMPLEMENTED_UNVERIFIED)

- Producer session: `producer-2026-12-28-pass3`
- Verifier session: pending independent session (`verifier_session_id != producer_session_id`)
- Status: `IMPLEMENTED_UNVERIFIED` (awaiting independent verifier sign-off)
- Execution environment: detached temp clone of `7cdc007` at `/tmp/dt_rehearsal_p3/repo` (cleaned up afterward).

### 1. Seed Draw and Refuse Event Pair (via `tools/rehearsal_probes.py`)

Command (accepted): `python3 tools/rehearsal_probes.py seed-draw SEED-GAP-AUDIT-1`
Exit code: `0`
Raw stdout:
`{"exit_code": 0, "outcome": "DRAWN", "probe": "seed_draw", "reason": "registered_in_assets_seeds", "seed_id": "SEED-GAP-AUDIT-1"}`

Command (refused): `python3 tools/rehearsal_probes.py seed-draw unregistered_probe_999`
Exit code: `1`
Raw stdout:
`{"exit_code": 1, "outcome": "REFUSED", "probe": "seed_draw", "reason": "unregistered_seed_id", "seed_id": "unregistered_probe_999"}`

### 2. Depth-Gate Refusal Fixture (via `tools/rehearsal_probes.py`)

Command: `python3 tools/rehearsal_probes.py depth-gate '{"new_properties":0,"new_dimensions":0,"new_relations":0,"connectivity_links":0}'`
Exit code: `1`
Raw stdout:
`{"exit_code": 1, "outcome": "REFUSED", "probe": "depth_gate", "refusing_test": "docs/expansion.md#substantive_test", "yield_figures": {"connectivity_links": 0, "new_dimensions": 0, "new_properties": 0, "new_relations": 0}}`

### 3. Unchallenged-Dimension Refusal Fixture

Command: `python3 tools/gate/check.py`
Exit code: `1`
Relevant raw stdout lines:
`L-16S unchallenged_dimension tests/fixtures/dimension_challenge_fixture.json: class has axes or additions and its challenge block carries no records (mechanical subset of L-16)`
`blocking findings: 2`
Note: all 20 newly populated `assets/dimensions/*.json` registers passed `L-16S` with zero convictions.

### 4. Dormant-Shaped Probe Rounds (via `tools/rehearsal_probes.py` and `tools/gate/check.py`)

Command (shallow zero-decision probe): `python3 tools/rehearsal_probes.py shallow-probe '{"prose_words":450,"decisions_recorded":0}'`
Exit code: `1`
Raw stdout:
`{"decisions_recorded": 0, "exit_code": 1, "outcome": "REFUSED_ZERO_DECISIONS", "probe": "shallow_zero_decision", "prose_words": 450}`

Command (repeat of closed item probe): `python3 tools/rehearsal_probes.py repeat-probe PIN-NOTICE-2026-12-28`
Exit code: `1`
Raw stdout:
`{"already_closed": true, "exit_code": 1, "outcome": "REFUSED_ALREADY_CLOSED", "probe": "repeat_closed_under_new_label", "ticket_id": "PIN-NOTICE-2026-12-28"}`

Command (drifted canonical value probe): `python3 tools/gate/check.py`
Exit code: `1`
Relevant raw stdout lines:
`L-03S superseded_value_present tests/fixtures/drift_lane_fixture.md: superseded term quadruped applied to the Prime Body (mechanical subset of L-03)`
`blocking findings: 2`

### 5. Rollback Rehearsal

- Proposed `WT-817cb43e581c` (`producer_session_id: "producer-2026-12-28-pass2"`), integrated into `ledger/defects.jsonl` (`added: 1, new_max_seq: 15`), committed on temp branch `rehearsal-rollback` (`175` rows).
- Executed `git revert --no-edit HEAD`: row count returned to `174` (matching base `174`).
- Post-revert verification: `graph/validate_graph.py` (`62` nodes, `98` edges, `122` flags, `0` findings), `sim/dormant_thread_ssot.py` (`PASS`, schema `1.1.0`), `ledger/STATUS.md` intact (`Configuration fingerprint: e54987eca2dd37f68a5d97e1d9e0908070ca4cfe0f3b1ca431e0a231a0480016`).
