# BOTW-NEW-07: Micro-Challenge Multi-Solution Rune-Combining and Puzzle-Reset Grammar

Owner ticket: `BOTW-NEW-07` (3-axis matrix: 4 x 4 x 3 = 48 states). Status: `implemented_unverified`.
Cross-references: `CAST-HUMAN-01`, `data/slices/slice_01_act1_opening.json`, `docs/lanes/LANE-B-RUNE-MAGIC-SPEC.md`.

## Orthogonal Axes and Exact Member Enums

- `solution_modality`: `DIRECT_PHYSICS_FORCE`, `RUNE_CIRCUIT_BYPASS`, `ENVIRONMENTAL_PROP`, `RESOURCE_TRADE_KEY`
- `key_object_state`: `INTACT_RESETTABLE`, `DISPLACED_OFF_STAGE`, `CONSUMED_EXPENDED`, `JAMMED_BLOCKED`
- `lock_reversibility`: `INSTANT_AUTO_RESET`, `MANUAL_LEVER_RESET`, `PERSISTENT_UNLOCKED`

## Illegal-Combo Guardrails

- `CONSUMED_EXPENDED` cannot stay `PERSISTENT_UNLOCKED` fail-closed if no alternate `solution_modality` exists.
- `JAMMED_BLOCKED` cannot register as solved without clearing or bypassing the lock state.
- Every micro-challenge node MUST declare at least 2 distinct valid `solution_modality` paths and a deterministic reset invariant preventing unrecoverable soft-locks.

## Multi-Solution and Reset Grammar Matrix (Anti-Collapse Baseline)

| `solution_modality` | `key_object_state` | `lock_reversibility` | Reset / Bypass Invariant |
| --- | --- | --- | --- |
| `DIRECT_PHYSICS_FORCE` | `DISPLACED_OFF_STAGE` | `INSTANT_AUTO_RESET` | Restores intact prop state cleanly on reset |
| `RUNE_CIRCUIT_BYPASS` | `JAMMED_BLOCKED` | `MANUAL_LEVER_RESET` | Clears lock state or routes alternate rune circuit |
| `ENVIRONMENTAL_PROP` | `INTACT_RESETTABLE` | `PERSISTENT_UNLOCKED` | Stays unlocked once valid modality succeeds |
| `RESOURCE_TRADE_KEY` | `CONSUMED_EXPENDED` | `MANUAL_LEVER_RESET` | Alternate physics/rune modality stays reachable |
