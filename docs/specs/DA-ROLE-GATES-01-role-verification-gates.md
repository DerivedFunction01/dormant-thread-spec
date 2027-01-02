# DA-ROLE-GATES-01: Role Verification Gates (`EARLY` / `ON_TIME` / `LATE` / `SOLO`)

Owner ticket: `DA-ROLE-GATES-01` (P2, `manager`, `non_blocking`). Status: `implemented_unverified`.
Target companion files: `tasks/sim-harness/TASK.md`, `tasks/playthrough/TASK.md`, `tasks/narrative/TASK.md`, `tasks/systems/TASK.md`, `tasks/world-merger/TASK.md`, `tasks/verifier/TASK.md`.
Cross-references: `DA-TIMING-MATRIX-01`, `DA-PREOP-WIRE-01`, `TRACE-DECAY-01`, `COV-DEEP-LIVING-01`.

## Required Gate Additions by Role

| Role `TASK.md` | Required Verification Gate |
| --- | --- |
| `tasks/sim-harness/TASK.md` | Pass explicit slice argument to `sim/dt_sim_validator.py` and verify executable-tick state deltas across `IMMEDIATE_T0 -> DAYS -> MONTHS -> YEARS` |
| `tasks/playthrough/TASK.md` | Exercise all four arrival-timing bands (`EARLY`, `ON_TIME`, `LATE`, `SOLO`) with zero Act 3 soft-locks |
| `tasks/narrative/TASK.md` | Confirm directional-mutation copy matches canonical band tokens and `DT-CULTURE-LOG-RECON-01` anchor IDs |
| `tasks/systems/TASK.md` | Validate `PARTIAL_FLAG_SAVED` disambiguation and multi-channel cover/leak transitions against `DA-PREOP-WIRE-01` |
| `tasks/world-merger/TASK.md` | Verify `TRACE-DECAY-01` physical scars, price shifts, and rumor drift mutate deterministically across off-screen ticks |
| `tasks/verifier/TASK.md` | Reject any candidate bundle missing arrival-timing parity, directional-mutation checks, or explicit slice invocation on `sim/dt_sim_validator.py` |

## Invariants

- All six role gates share the exact canonical band tokens `EARLY`, `ON_TIME`, `LATE`, and `SOLO`.
- No role gate may pass solely on static prose checks when an executable-tick delta or explicit slice argument is required.
