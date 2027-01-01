# ADR-021: Data and checker corrections from the root-cause review

## Basis

- An owner-commissioned root-cause review raised five repo-side items covering the coverage grids, the routes register, the entity-uniqueness checker, the slice-integrity and locked-rulings checks, and the simulator state model. Each item was verified against the tree before any change; the full evidence stands in the review record held outside the repo. Three corrections are mechanical and land with this record. The remaining findings change a governing contract or a model's meaning, so they stand as ledger ticket candidates, not as changes here.

## Decision

- The stale coverage text is corrected in its owning files. `tasks/manager/TASK.md` and `checklists/round-checks.md` stated that the coverage grids stand at zero cells; the grids stand populated, with every cell in the empty or thin state and their quality sums uncomputed. Both faces now state the present, and the round-checks coverage item names the quality-sum producer as the condition for the grid audit. No coverage ratio floor is created: `docs/expansion.md` declares grid coverage and the per-cell quality sum to be telemetry, and no contract in the tree declares a floor.
- `tools/gate/check_entity_uniqueness.py` is read-only by default. A check run recomputes the uniqueness ledger and compares it against the tracked copy at `docs/world/entity_uniqueness_ledger.json`, reporting a mismatch as a failure, and never writes. Regeneration is an explicit act under a `--write` flag. The stale pointer in `checklists/round-checks.md` naming an `assets/` path for that ledger is corrected to its actual home.
- `sim/dt_sim_validator.py` fails closed on a structured initial value. A slice variable whose initial value is an object or an array now raises ERR_STRUCTURED_INITIAL_VALUE instead of being silently stringified into the flat state. No slice in the tree declares such a value, so no current verdict changes; the flat scalar state model itself is unchanged and stands as the declared variable model of the slice contracts.

## Consequences

- A uniqueness run through the headless check runner now leaves the working tree untouched; a stale tracked ledger fails the run until a deliberate regeneration lands.
- The findings held as ticket candidates (the routes register's restated transport constants and its terrain-blind burn derivation, the quality-sum producer that `docs/expansion.md` promises and the tree lacks, the thin forms of the slice-integrity and locked-rulings checks, and the entity domains the uniqueness checker skips) each carry their evidence in the review record and enter the ledger through the ledger tool when the parent act files them.
