# BOTW-NEW-07: Micro-Challenge Multi-Solution Rune-Combining and Puzzle-Reset Grammar

Owner ticket: `BOTW-NEW-07` (P1, blocking, 3-axis matrix: 4 x 4 x 3 = 48 states). Status: `implemented_unverified`.
Seed basis: Breath of the Wild. Dependencies: `CAST-HUMAN-01`.
Anchors: `docs/lanes/LANE-B-RUNE-MAGIC-SPEC.md:272`, `docs/lanes/LANE-B-RUNE-MAGIC-SPEC.md:491`, `data/slices/slice_01_act1_opening.json:1`.

## Orthogonal Axes and Exact Member Enums

- `solution_modality`: `DIRECT_PHYSICS_FORCE`, `RUNE_CIRCUIT_BYPASS`, `ENVIRONMENTAL_PROP`, `RESOURCE_TRADE_KEY`
- `key_object_state`: `INTACT_RESETTABLE`, `DISPLACED_OFF_STAGE`, `CONSUMED_EXPENDED`, `JAMMED_BLOCKED`
- `lock_reversibility`: `INSTANT_AUTO_RESET`, `MANUAL_LEVER_RESET`, `PERSISTENT_UNLOCKED`

Cardinality check: 4 x 4 x 3 = 48 addressable states.

## Schema Contract (Challenge Node Record Fields)

Each micro-challenge node references canonical rune-circuit and casting-tier bounds owned by `CAST-HUMAN-01` and `docs/lanes/LANE-B-RUNE-MAGIC-SPEC.md` rather than restating constants in prose:

- `challenge_node_id`: unique identifier string
- `solution_modality`: enum member from `solution_modality`
- `valid_modalities`: list of distinct `solution_modality` values (length MUST be >= 2 for every challenge node)
- `key_object_state`: enum member from `key_object_state`
- `lock_reversibility`: enum member from `lock_reversibility`
- `reset_restores_state`: `INTACT_RESETTABLE` when `INSTANT_AUTO_RESET` or `MANUAL_LEVER_RESET` fires
- `alternate_modality_reachable`: boolean (must be true when any prop enters `CONSUMED_EXPENDED` or `JAMMED_BLOCKED`)
- `lock_solved`: boolean (must be false while `key_object_state = JAMMED_BLOCKED` and unbypassed)
- `guardrail_violation`: boolean (must be false for legal transitions)

## Cross-Effects

- `solution_modality x key_object_state` guarantees at least two valid modalities remain declared and reachable even if one physical prop breaks or is consumed.
- `DISPLACED_OFF_STAGE` pairs strictly with `INSTANT_AUTO_RESET` or `MANUAL_LEVER_RESET` to restore `INTACT_RESETTABLE` and eliminate physics soft-locks.
- `RUNE_CIRCUIT_BYPASS` operates within the Option 3 mana-inert external crystal/chalk circuit rules owned by `CAST-HUMAN-01` (never drawing from an internal biological pool on the player bot).
- `ENVIRONMENTAL_PROP` and `RESOURCE_TRADE_KEY` provide systemic non-rune fallback modalities when `JAMMED_BLOCKED` stalls a direct latch or rune circuit.

## Illegal-Combo Guardrails

- `CONSUMED_EXPENDED` cannot leave a challenge node in `PERSISTENT_UNLOCKED` fail-closed state if no alternate `solution_modality` exists (`alternate_modality_reachable = false` is rejected).
- `JAMMED_BLOCKED` cannot register `lock_solved = true` without first clearing the jam or resolving via an alternate bypassed modality.
- Any micro-challenge node declaring fewer than 2 distinct `valid_modalities` is rejected as brittle.
- `DISPLACED_OFF_STAGE` paired with `PERSISTENT_UNLOCKED` without a reset lever or auto-reset trigger is disallowed.

## Multi-Solution and Puzzle-Reset Matrix (Anti-Collapse Baseline)

| `solution_modality` | `key_object_state` | `lock_reversibility` | Required Outcome & Reset Behavior |
| --- | --- | --- | --- |
| `DIRECT_PHYSICS_FORCE` | `INTACT_RESETTABLE` | `INSTANT_AUTO_RESET` | Valid baseline solve; auto-reset restores `INTACT_RESETTABLE` cleanly |
| `DIRECT_PHYSICS_FORCE` | `DISPLACED_OFF_STAGE` | `INSTANT_AUTO_RESET` | Off-stage prop detected; auto-reset returns prop to `INTACT_RESETTABLE` |
| `RUNE_CIRCUIT_BYPASS` | `JAMMED_BLOCKED` | `MANUAL_LEVER_RESET` | Direct latch blocked; manual reset or circuit bypass clears lock without silent pass |
| `RUNE_CIRCUIT_BYPASS` | `CONSUMED_EXPENDED` | `PERSISTENT_UNLOCKED` | Allowed only when `alternate_modality_reachable = true` (e.g., `ENVIRONMENTAL_PROP`) |
| `ENVIRONMENTAL_PROP` | `DISPLACED_OFF_STAGE` | `MANUAL_LEVER_RESET` | Manual lever resets prop stage and preserves >= 2 valid modalities |
| `ENVIRONMENTAL_PROP` | `INTACT_RESETTABLE` | `PERSISTENT_UNLOCKED` | Solved state persists cleanly without re-locking player out |
| `RESOURCE_TRADE_KEY` | `CONSUMED_EXPENDED` | `MANUAL_LEVER_RESET` | Expended key triggers alternate-modality check; reset restores retryable gate |
| `RESOURCE_TRADE_KEY` | `JAMMED_BLOCKED` | `INSTANT_AUTO_RESET` | `lock_solved = false` while jammed; auto-reset returns mechanism to `INTACT_RESETTABLE` |

## Acceptance Criteria

1. Puzzle schema validates `len(set(valid_modalities)) >= 2` for every micro-challenge node.
2. Reset grammar (`INSTANT_AUTO_RESET` and `MANUAL_LEVER_RESET`) deterministically restores `DISPLACED_OFF_STAGE` props back to `INTACT_RESETTABLE`.
3. `JAMMED_BLOCKED` never resolves as solved without clearing the jam or completing a distinct bypass modality.
4. `CONSUMED_EXPENDED` never causes an unrecoverable soft-lock because at least one alternate `solution_modality` remains reachable.

## Pre-Code Verification Checks

- Audit test rejects any challenge node with fewer than 2 distinct `solution_modality` values.
- Reset test verifies `DISPLACED_OFF_STAGE` transitions cleanly back to `INTACT_RESETTABLE` under both `INSTANT_AUTO_RESET` and `MANUAL_LEVER_RESET`.
- Jam test confirms `JAMMED_BLOCKED` enforces `lock_solved = false` until cleared or bypassed.
- Alternate-path test confirms `CONSUMED_EXPENDED` retains `alternate_modality_reachable = true`.
