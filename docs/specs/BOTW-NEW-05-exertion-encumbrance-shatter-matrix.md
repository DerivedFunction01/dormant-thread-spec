# BOTW-NEW-05: Exertion Wheel, Carry-Mass Encumbrance and Last-Charge Tool-Shatter Improvisation

Owner ticket: `BOTW-NEW-05` (P1, blocking, 4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Seed basis: Breath of the Wild. Dependencies: `GEAR-HUMAN-01`.
Anchors: `docs/lanes/LANE-J-COMBAT-STEALTH-DETECTION.md:532`, `docs/lanes/LANE-A-HARDWARE-COMPUTE-SPECS.md:1523`, `assets/coverage/hardware.json:1`.

## Orthogonal Axes and Exact Member Enums

- `exertion_band`: `FRESH_RESERVE`, `STRAINED_MID`, `EXHAUSTION_WARNING`, `COLLAPSED_RECOVER`
- `encumbrance_tier`: `LIGHT_AGILE`, `BALANCED_LOAD`, `HEAVY_SLOW`, `OVERBURDEN_DRAG`
- `tool_integrity_state`: `FULL_SERVICE`, `WORN_DEGRADED`, `LAST_CHARGE_CRIT`, `SHATTERED_SCRAP`
- `improvisation_verb`: `CONSERVE_SAFE_SWING`, `POWER_CRIT_SHATTER`, `THROW_DISARM_BREAK`, `EMERGENCY_SUBSTITUTE`

Cardinality check: 4 x 4 x 4 x 4 = 256 addressable states.

## Schema Contract (State Record Fields)

Each evaluated action step under this spec exposes the following typed fields (prose references authoritative numeric tables owned by `GEAR-HUMAN-01` and `assets/coverage/hardware.json` rather than restating constants):

- `exertion_band`: enum member from `exertion_band`
- `encumbrance_tier`: enum member from `encumbrance_tier`
- `tool_integrity_state`: enum member from `tool_integrity_state`
- `improvisation_verb`: enum member from `improvisation_verb`
- `stamina_cost_mult`: float > 0 derived from `exertion_band x encumbrance_tier`
- `recovery_delay_ticks`: integer >= 0; strictly increases from `LIGHT_AGILE` to `OVERBURDEN_DRAG`
- `burst_impact_mult`: float >= 1.0 (amplified only on `LAST_CHARGE_CRIT` shatter actions)
- `tool_destroyed_on_resolve`: boolean (true when `POWER_CRIT_SHATTER` or `THROW_DISARM_BREAK` resolves from `LAST_CHARGE_CRIT`)
- `next_integrity_state`: enum member from `tool_integrity_state`
- `guardrail_violation`: boolean (must be false for legal transitions)

## Cross-Effects

- `exertion_band x encumbrance_tier` scales stamina recovery delay and sprint cost deterministically. Moving from `LIGHT_AGILE` to `OVERBURDEN_DRAG` monotonically increases `recovery_delay_ticks` and `stamina_cost_mult`.
- `LAST_CHARGE_CRIT` paired with `POWER_CRIT_SHATTER` trades permanent tool destruction (`next_integrity_state = SHATTERED_SCRAP`, `tool_destroyed_on_resolve = true`) for amplified burst impact or breach force (`burst_impact_mult > 1.0`).
- `LAST_CHARGE_CRIT` paired with `THROW_DISARM_BREAK` consumes the tool at range to force a disarm/stagger window and transitions `tool_integrity_state` to `SHATTERED_SCRAP`.
- `CONSERVE_SAFE_SWING` preserves remaining durability longer by capping impact output and avoiding forced shatter multipliers.
- `EMERGENCY_SUBSTITUTE` routes around a `SHATTERED_SCRAP` slot using improvised low-precision fallback tools at increased stamina cost and reduced precision.

## Illegal-Combo Guardrails

- `SHATTERED_SCRAP` cannot execute `FULL_SERVICE` clean precision actions; any attempt must be rejected or rerouted to `EMERGENCY_SUBSTITUTE` with degraded precision.
- `COLLAPSED_RECOVER` cannot execute `POWER_CRIT_SHATTER` without first completing mandatory recovery ticks.
- `OVERBURDEN_DRAG` cannot share identical `recovery_delay_ticks` or sprint cost multipliers with `LIGHT_AGILE` within the same `exertion_band`.
- `tool_destroyed_on_resolve = true` must always transition `next_integrity_state` to `SHATTERED_SCRAP`; no hidden durability restore on shatter.

## Exertion, Encumbrance and Shatter Matrix (Anti-Collapse Baseline)

| `exertion_band` | `encumbrance_tier` | `tool_integrity_state` | `improvisation_verb` | Required Outcome & Next State |
| --- | --- | --- | --- | --- |
| `FRESH_RESERVE` | `LIGHT_AGILE` | `FULL_SERVICE` | `CONSERVE_SAFE_SWING` | Baseline stamina cost, zero extra recovery delay, remains `FULL_SERVICE` |
| `STRAINED_MID` | `BALANCED_LOAD` | `WORN_DEGRADED` | `CONSERVE_SAFE_SWING` | Moderate stamina drain, conserved swing delays break, remains `WORN_DEGRADED` |
| `FRESH_RESERVE` | `BALANCED_LOAD` | `LAST_CHARGE_CRIT` | `POWER_CRIT_SHATTER` | Burst impact amplified, tool destroyed, `next_integrity_state = SHATTERED_SCRAP` |
| `STRAINED_MID` | `HEAVY_SLOW` | `LAST_CHARGE_CRIT` | `THROW_DISARM_BREAK` | Range disarm/stagger emitted, heavy recovery penalty, `next_integrity_state = SHATTERED_SCRAP` |
| `EXHAUSTION_WARNING` | `OVERBURDEN_DRAG` | `WORN_DEGRADED` | `CONSERVE_SAFE_SWING` | Max stamina cost & recovery delay multiplier vs `LIGHT_AGILE`, warning cue emitted |
| `EXHAUSTION_WARNING` | `OVERBURDEN_DRAG` | `SHATTERED_SCRAP` | `EMERGENCY_SUBSTITUTE` | Precision locked out, degraded improvised fallback allowed at high stamina cost |
| `COLLAPSED_RECOVER` | `HEAVY_SLOW` | `LAST_CHARGE_CRIT` | `POWER_CRIT_SHATTER` | Blocked by guardrail until recovery ticks complete; zero burst emitted |
| `COLLAPSED_RECOVER` | `LIGHT_AGILE` | `SHATTERED_SCRAP` | `CONSERVE_SAFE_SWING` | Blocked by dual guardrail (`COLLAPSED_RECOVER` + `SHATTERED_SCRAP`); precision reuse rejected |

## Acceptance Criteria

1. Exertion wheel integrates encumbrance multiplier and recovery cooldowns deterministically across all 4 x 4 = 16 `(exertion_band, encumbrance_tier)` pairs.
2. Last-charge shatter (`POWER_CRIT_SHATTER` or `THROW_DISARM_BREAK` from `LAST_CHARGE_CRIT`) emits a distinct burst output and transitions the tool strictly to `SHATTERED_SCRAP`.
3. Equipping or dropping mass to move between `LIGHT_AGILE` and `OVERBURDEN_DRAG` measurably shifts stamina cost and recovery delay; flat or decorative encumbrance fails the gate.
4. `SHATTERED_SCRAP` strictly blocks `FULL_SERVICE` clean precision reuse across every `exertion_band`.

## Pre-Code Verification Checks

- Unit test verifies `OVERBURDEN_DRAG` slows stamina recovery (`recovery_delay_ticks` strictly greater) vs `LIGHT_AGILE` for identical `exertion_band`.
- State test confirms `SHATTERED_SCRAP` blocks precision reuse and requires `EMERGENCY_SUBSTITUTE` or replacement.
- Transition test confirms `LAST_CHARGE_CRIT` + `POWER_CRIT_SHATTER` sets `tool_destroyed_on_resolve = true`, emits amplified burst impact, and lands in `SHATTERED_SCRAP`.
- Guardrail test confirms `COLLAPSED_RECOVER` rejects `POWER_CRIT_SHATTER` until recovery ticks finish.
