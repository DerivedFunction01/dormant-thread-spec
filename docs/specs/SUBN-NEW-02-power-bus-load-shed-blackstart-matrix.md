# SUBN-NEW-02: Cascading Power-Bus Load-Shedding, Breaker Trip and Black-Start Recovery Protocol

Owner ticket: `SUBN-NEW-02` (P1, blocking, 4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Seed basis: Subnautica. Dependencies: `SUBN-NEW-10`.
Anchors: `docs/lanes/LANE-A-HARDWARE-COMPUTE-SPECS.md:1523`, `sim/constants.py:1`, `assets/coverage/hardware.json:1`.

## Orthogonal Axes and Exact Member Enums

- `bus_priority_tier`: `LIFE_SUPPORT_CRIT`, `COMMS_AND_SENSOR`, `FABRICATION_AUX`, `LIGHTING_COMFORT`
- `fault_mode`: `OVERLOAD_TRIP`, `SHORT_GROUND`, `BROWN_OUT_DIP`, `SOURCE_LOSS_ZERO`
- `load_shed_policy`: `SHED_COMFORT_FIRST`, `EQUAL_BROWN_OUT`, `MANUAL_OPERATOR_LOCK`, `EMERGENCY_RESERVE_ONLY`
- `recovery_stage`: `FAULTED_ISOLATED`, `AUX_BOOT_CHECK`, `SHED_PARTIAL_ONLINE`, `FULL_BUS_NOMINAL`

Cardinality check: 4 x 4 x 4 x 4 = 256 addressable states.

## Schema Contract (State Record Fields)

Each evaluated power-bus tick references authoritative generation/battery constants owned by `sim/constants.py` and `SUBN-NEW-10` rather than restating numeric literals in prose:

- `bus_priority_tier`: enum member from `bus_priority_tier`
- `fault_mode`: enum member from `fault_mode`
- `load_shed_policy`: enum member from `load_shed_policy`
- `recovery_stage`: enum member from `recovery_stage`
- `breaker_state`: `CLOSED`, `TRIPPED`, or `ISOLATED_LOCKOUT`
- `fault_cleared`: boolean (must be true before transitioning out of `FAULTED_ISOLATED` on `SHORT_GROUND`)
- `aux_boot_checks_passed`: boolean (required before entering `SHED_PARTIAL_ONLINE` after `SOURCE_LOSS_ZERO`)
- `peak_draw_allowed`: boolean (false for `FABRICATION_AUX` under `EMERGENCY_RESERVE_ONLY`)
- `next_recovery_stage`: enum member from `recovery_stage`
- `guardrail_violation`: boolean (must be false for legal transitions)

## Cross-Effects

- `bus_priority_tier x load_shed_policy` deterministically sheds non-critical tiers in descending tier order (`LIGHTING_COMFORT`, then `FABRICATION_AUX`, then `COMMS_AND_SENSOR`) before dropping `LIFE_SUPPORT_CRIT`.
- `SOURCE_LOSS_ZERO` forces an ordered black-start sequence: `FAULTED_ISOLATED` -> `AUX_BOOT_CHECK` -> `SHED_PARTIAL_ONLINE` -> `FULL_BUS_NOMINAL`. Direct jumps from `FAULTED_ISOLATED` to `FULL_BUS_NOMINAL` are disallowed.
- `SHORT_GROUND` immediately sets `breaker_state = ISOLATED_LOCKOUT` and blocks `FULL_BUS_NOMINAL` until `fault_cleared = true`.
- `OVERLOAD_TRIP` trips the offending non-critical branch first under `SHED_COMFORT_FIRST`, protecting `LIFE_SUPPORT_CRIT` continuity.
- `BROWN_OUT_DIP` applies reduced bus voltage behavior under `EQUAL_BROWN_OUT` unless `MANUAL_OPERATOR_LOCK` pins a critical tier to full draw.

## Illegal-Combo Guardrails

- `FULL_BUS_NOMINAL` cannot resume while an unisolated `SHORT_GROUND` fault remains active (`fault_cleared = false`).
- `EMERGENCY_RESERVE_ONLY` cannot run `FABRICATION_AUX` at full peak draw (`peak_draw_allowed` must be false).
- `SOURCE_LOSS_ZERO` cannot skip `AUX_BOOT_CHECK` during black-start recovery.
- `SHED_COMFORT_FIRST` cannot shed `LIFE_SUPPORT_CRIT` while `LIGHTING_COMFORT` or `FABRICATION_AUX` remains energized on the same deficit bus.

## Power-Bus Load-Shed and Black-Start Matrix (Anti-Collapse Baseline)

| `bus_priority_tier` | `fault_mode` | `load_shed_policy` | `recovery_stage` | Required Outcome & Transition |
| --- | --- | --- | --- | --- |
| `LIGHTING_COMFORT` | `OVERLOAD_TRIP` | `SHED_COMFORT_FIRST` | `SHED_PARTIAL_ONLINE` | Comfort tier shed first; `LIFE_SUPPORT_CRIT` stays online |
| `LIFE_SUPPORT_CRIT` | `OVERLOAD_TRIP` | `SHED_COMFORT_FIRST` | `SHED_PARTIAL_ONLINE` | Critical tier preserved via upstream load shedding |
| `FABRICATION_AUX` | `SHORT_GROUND` | `MANUAL_OPERATOR_LOCK` | `FAULTED_ISOLATED` | Breaker isolated (`ISOLATED_LOCKOUT`); `FULL_BUS_NOMINAL` blocked until cleared |
| `FABRICATION_AUX` | `BROWN_OUT_DIP` | `EMERGENCY_RESERVE_ONLY` | `SHED_PARTIAL_ONLINE` | `peak_draw_allowed = false`; heavy fabrication locked out |
| `COMMS_AND_SENSOR` | `BROWN_OUT_DIP` | `EQUAL_BROWN_OUT` | `SHED_PARTIAL_ONLINE` | Equal brown-out throttle applied without silent full-power pass |
| `LIFE_SUPPORT_CRIT` | `SOURCE_LOSS_ZERO` | `EMERGENCY_RESERVE_ONLY` | `FAULTED_ISOLATED` | Drops to reserve floor; must step into `AUX_BOOT_CHECK` before load restore |
| `COMMS_AND_SENSOR` | `SOURCE_LOSS_ZERO` | `SHED_COMFORT_FIRST` | `AUX_BOOT_CHECK` | Staged boot verification active; advances to `SHED_PARTIAL_ONLINE` only when passed |
| `LIFE_SUPPORT_CRIT` | `OVERLOAD_TRIP` | `MANUAL_OPERATOR_LOCK` | `FULL_BUS_NOMINAL` | Allowed only when deficit resolved and `fault_cleared = true` |

## Acceptance Criteria

1. Power bus model defines all four priority tiers, explicit breaker states (`CLOSED`, `TRIPPED`, `ISOLATED_LOCKOUT`), and ordered black-start sequencing across `recovery_stage`.
2. Load shedding preserves `LIFE_SUPPORT_CRIT` deterministically ahead of lower-priority tiers under `SHED_COMFORT_FIRST` and `EMERGENCY_RESERVE_ONLY`.
3. `SHORT_GROUND` blocks `FULL_BUS_NOMINAL` until isolated and cleared; flat infinite-wire power pools fail the gate.
4. `SOURCE_LOSS_ZERO` requires completing `AUX_BOOT_CHECK` before energizing `SHED_PARTIAL_ONLINE` or `FULL_BUS_NOMINAL`.

## Pre-Code Verification Checks

- Fault test confirms `SHORT_GROUND` trips breaker to `ISOLATED_LOCKOUT` and blocks `FULL_BUS_NOMINAL` while `fault_cleared = false`.
- Black-start test validates ordered transitions `FAULTED_ISOLATED` -> `AUX_BOOT_CHECK` -> `SHED_PARTIAL_ONLINE` -> `FULL_BUS_NOMINAL` on `SOURCE_LOSS_ZERO`.
- Shedding test confirms `LIGHTING_COMFORT` drops before `LIFE_SUPPORT_CRIT` under `OVERLOAD_TRIP` + `SHED_COMFORT_FIRST`.
- Reserve test confirms `EMERGENCY_RESERVE_ONLY` rejects full peak draw on `FABRICATION_AUX`.
