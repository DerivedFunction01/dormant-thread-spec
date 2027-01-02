# DA-PREOP-WIRE-01: Opening-Matrix ID Wiring and `PARTIAL_FLAG_SAVED` Disambiguation

Owner ticket: `DA-PREOP-WIRE-01` (P1, `systems`, `blocking`). Status: `implemented_unverified`.
Target companion files: `graph/storyline.json`, `data/slices/slice_01_act1_opening.json`.
Cross-references: `PREOP-BURN-IN-SIM-01`, `DA-TIMING-MATRIX-01`, `DT-FC-TOO-EARLY-01`.

## Wiring Contract for the 16 Opening-Matrix IDs

- Every `[PROPOSED_NEW_FLAG]`, `[PROPOSED_NEW_CLUE]`, and `[PROPOSED_SCHEMA_FIELD]` token introduced in the opening-matrix design maps 1-to-1 into canonical keys across `graph/storyline.json` and `data/slices/slice_01_act1_opening.json` (zero orphaned proposal tags).
- Act 2+ off-screen mutation ripples are keyed by wakeup direction (`EARLY`, `ON_TIME`, `LATE`, `SOLO`) so downstream slices consume deterministic mutations instead of unflagged branching.

## `PARTIAL_FLAG_SAVED` Disambiguation

| State | Meaning | Downstream Consumer Behavior |
| --- | --- | --- |
| `PARTIAL_FLAG_SAVED` (scoped) | Only the completed sub-objective flags persisted before interruption or brownout | Resume missing sub-objective only; never replay already latched clues |
| `FULL_FLAG_COMMITTED` | Complete opening-matrix tuple persisted cleanly to save state | Advance directly to Act 1 -> Act 2 transition evaluation |
| `UNSAVED_VOLATILE` | Interrupted before checkpoint flush (`SAFE_HALT` / blackout) | Roll back volatile flags cleanly; retain immutable prior latches |

## Invariants

- Wakeup-direction ripples MUST match the canonical `DA-TIMING-MATRIX-01` band tokens (`EARLY`, `ON_TIME`, `LATE`, `SOLO`).
- Disambiguated `PARTIAL_FLAG_SAVED` records MUST list exact latched sub-flag keys so Act 2+ consumers never infer unrecorded completion.
