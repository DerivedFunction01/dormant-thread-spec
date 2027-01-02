# DT-GOLEM-REVENG-01: B-27 Ruin Sentinel Reverse-Engineering Pipeline

- Ticket ID: `DT-GOLEM-REVENG-01`
- Priority: `P0` (`blocking`)
- Owner Lane: `systems`
- Target Surface: `docs/specs/dt-golem-reveng-01-b27-reverse-engineering.md`
- Producer Status: `implemented_unverified` (awaiting independent verifier review)
- Scope: Pre-code deterministic specification only. Zero runtime LLM calls, zero visual or audio asset contracts.
- Coupling: `elapsed_time_band`, `PREOP-BURN-IN-SIM-01`, `DT-SUMMON-VM-OPCODES-01`, `DT-SUMMON-MEMORY-STAKES-01`

## 1. Pipeline Overview

This specification defines the deterministic reverse-engineering pipeline by which the stranded unit converts a dormant **B-27 Ruin Sentinel** specimen into an understood, reproducible construct architecture without skipping discovery stages or granting instant blueprint unlocks.

Sequential pipeline stages:

1. `BASALT_WEDGE_PAUSE`: physical stabilization of a disabled B-27 sentinel pinned in basalt wedge geometry.
2. `CIRCUIT_SCAN`: non-destructive structural and rune-bus trace capture yielding raw topology graphs with unresolved fault edges.
3. `POD_RUNE_BENCH_SIM`: offline bench simulation validating opcode timing, thermal envelopes, and power-rail draws against pre-op baselines (`PREOP-BURN-IN-SIM-01`).
4. `ITERATIVE_BUILD_V0_TO_V3`: staged fabrication from brittle bench prototype (`v0`) through field-viable chassis (`v3`), gated by `elapsed_time_band`.

## 2. Stage Schema and Gate Transitions

Every B-27 reverse-engineering record exposes the following typed fields:

- `specimen_id`: unique sentinel identifier (e.g., `B27-SENTINEL-01`)
- `pipeline_stage`: `BASALT_WEDGE_PAUSE` | `CIRCUIT_SCAN` | `POD_RUNE_BENCH_SIM` | `ITERATIVE_BUILD_V0` | `ITERATIVE_BUILD_V1` | `ITERATIVE_BUILD_V2` | `ITERATIVE_BUILD_V3`
- `scan_completeness_pct`: numeric `[0.0, 100.0]`
- `bench_sim_pass`: boolean (true only after `POD_RUNE_BENCH_SIM` passes thermal, timing, and opcode-safety invariants)
- `elapsed_time_band`: enum coupled to world clock progression (`EARLY_SHORT`, `MID_SEASON`, `LONG_BURN`, `EXTENDED_CAMPAIGN`)
- `burn_in_hours_completed`: numeric accumulated bench hours linked to `PREOP-BURN-IN-SIM-01`
- `fault_modes_open`: list of unresolved failure codes discovered in the current revision
- `artifact_revision`: `v0` | `v1` | `v2` | `v3`

## 3. Iterative Revision Ladder (`v0` -> `v3`)

| Revision | Minimum Stage Gate | Key Capabilities | Known Failure Envelope | Minimum `elapsed_time_band` |
| --- | --- | --- | --- | --- |
| `v0` | `POD_RUNE_BENCH_SIM` pass | Static tether bench activation; basic joint actuation only | High bus ripple; zero autonomous patrol; thermal trip after short run | `EARLY_SHORT` |
| `v1` | `v0` bench log complete + ripple patch | Short tethered step test; manual stop/go command loop | Uncompensated slope slip; fragile basalt-pin joint shear | `EARLY_SHORT` |
| `v2` | `v1` field stress log + `PREOP-BURN-IN-SIM-01` pass | Untethered waypoint loop; basic fault halt and safe sleep | Limited battery window; reduced torque under cold load | `MID_SEASON` |
| `v3` | `v2` burn-in survival + opcode sandbox lock | Field-viable sentinel architecture; bounded autonomous routines | Enforces squad-cap and memory-stake ceilings; zero infinite loop | `LONG_BURN` |

## 4. Coupling to `PREOP-BURN-IN-SIM-01` and `elapsed_time_band`

1. **No Instant Mastery:** Bypassing `CIRCUIT_SCAN` or `POD_RUNE_BENCH_SIM` to jump directly from `BASALT_WEDGE_PAUSE` to `v2` or `v3` is prohibited.
2. **Burn-In Requirement:** Advancing from `v1` to `v2` requires a recorded `PREOP-BURN-IN-SIM-01` pass verifying that thermal drift, bus brownout recovery, and watchdog halt thresholds remain inside safe bounds.
3. **Time-Band Realism:** Revision gates bind strictly to `elapsed_time_band` so major reverse-engineering leaps reflect genuine bench time, failed iterations, and material wear rather than single-tick crafting.
4. **Basalt-Wedge Safety:** During `BASALT_WEDGE_PAUSE`, cutting live power rails or wedging the primary actuator prevents runaway reflex cycling during `CIRCUIT_SCAN`.

## 5. Illegal-Combo Guardrails

Implementations and validation harnesses must reject:

1. Transitioning to `ITERATIVE_BUILD_V2` or `ITERATIVE_BUILD_V3` with `bench_sim_pass == false`.
2. Jumping directly from `BASALT_WEDGE_PAUSE` to `ITERATIVE_BUILD_V1`, `V2`, or `V3` without completing `CIRCUIT_SCAN` and `POD_RUNE_BENCH_SIM`.
3. Declaring `ITERATIVE_BUILD_V3` ready under `elapsed_time_band == EARLY_SHORT`.
4. Running unshielded live-power `CIRCUIT_SCAN` without wedge stabilization or hardware watchdog clamp.

## 6. Verification Checks

- **VC-1 (Stage Order):** Transition test enforces strict sequential progression `BASALT_WEDGE_PAUSE -> CIRCUIT_SCAN -> POD_RUNE_BENCH_SIM -> v0 -> v1 -> v2 -> v3`.
- **VC-2 (Burn-In Gate):** Gate test rejects `v2` unlock when `PREOP-BURN-IN-SIM-01` status is incomplete or failed.
- **VC-3 (Time-Band Gate):** Clock test rejects `v3` completion while `elapsed_time_band == EARLY_SHORT`.
- **VC-4 (Wedge Safety):** Safety test flags unstabilized `CIRCUIT_SCAN` attempts as invalid.
