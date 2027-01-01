# SUBN-NEW-04: Vertical Depth/Elevation Strata, Pressure-Envelope Gating and Thermocline Transitions

Owner ticket: `SUBN-NEW-04` (P1, blocking, 4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Seed basis: Subnautica. Dependencies: `TECH-TREE-01`.
Anchors: `docs/lanes/LANE-I-SITES-RUINS-CAMPS-TOWNS-ECOSYSTEMS.md:1361`, `docs/lanes/LANE-A-HARDWARE-COMPUTE-SPECS.md:1523`, `assets/coverage/sites.json:1`.

## Orthogonal Axes and Exact Member Enums

- `vertical_stratum`: `SURFACE_SUNLIT`, `TWILIGHT_SHELF`, `DEEP_ABYSS_ZONE`, `EXTREME_TRENCH_FLOOR`
- `envelope_limit_axis`: `PRESSURE_CRUSH`, `THERMAL_EXTREME`, `HYPOXIA_THIN_AIR`, `SIGNAL_BLACKOUT`
- `transition_signifier`: `THERMOCLINE_SHIMMER`, `LIGHT_DROP_BAND`, `AUDIO_CREAK_WARNING`, `COMMS_STATIC_WALL`
- `suit_chassis_rating`: `MK0_BASIC_SHELL`, `MK1_REINFORCED`, `MK2_DEEP_ENV`, `MK3_EXTREME_RIG`

Cardinality check: 4 x 4 x 4 x 4 = 256 addressable states.

## Schema Contract (State Record Fields)

Each evaluated stratum boundary or dwell tick references authoritative chassis and site thresholds owned by `TECH-TREE-01` and `assets/coverage/sites.json` rather than restating numeric literals in prose:

- `vertical_stratum`: enum member from `vertical_stratum`
- `envelope_limit_axis`: enum member from `envelope_limit_axis`
- `transition_signifier`: enum member from `transition_signifier`
- `suit_chassis_rating`: enum member from `suit_chassis_rating`
- `envelope_status`: `WITHIN_RATED`, `WARNING_TICK`, `BREACH_DAMAGE`, or `BLOCKED_INVALID`
- `warning_ticks_emitted`: integer >= 0 (must be > 0 prior to transitioning into lethal breach failure)
- `dwell_damage_per_tick`: float >= 0 (zero for `WITHIN_RATED`; strictly positive for unrated `PRESSURE_CRUSH` or `THERMAL_EXTREME`)
- `boundary_signifier_present`: boolean (must be true at every stratum boundary)
- `guardrail_violation`: boolean (must be false for legal transitions)

## Cross-Effects

- `vertical_stratum x suit_chassis_rating` determines safe dwell (`WITHIN_RATED`) versus escalating crush/thermal/hypoxia damage ticks (`WARNING_TICK` -> `BREACH_DAMAGE`).
- `transition_signifier` fires clearly prior to crossing into an unrated `envelope_limit_axis` so players receive readable physical cues instead of invisible walls.
- Each stratum rank pairs monotonically with chassis ratings: `MK0_BASIC_SHELL` holds `SURFACE_SUNLIT`, `MK1_REINFORCED` holds up to `TWILIGHT_SHELF`, `MK2_DEEP_ENV` holds up to `DEEP_ABYSS_ZONE`, and `MK3_EXTREME_RIG` is required for `EXTREME_TRENCH_FLOOR`.
- Exceeding the rated envelope emits progressive `WARNING_TICK` cues (`AUDIO_CREAK_WARNING`, `THERMOCLINE_SHIMMER`, `COMMS_STATIC_WALL`) before escalating into lethal failure.

## Illegal-Combo Guardrails

- `MK0_BASIC_SHELL` in `EXTREME_TRENCH_FLOOR` cannot maintain zero-damage dwell stability (`envelope_status` must be `WARNING_TICK` or `BREACH_DAMAGE`, never `WITHIN_RATED`).
- `SURFACE_SUNLIT` baseline cannot trigger `DEEP_ABYSS_ZONE` crush damage (`PRESSURE_CRUSH` dwell damage must be zero at `SURFACE_SUNLIT`).
- No stratum boundary may transition into a higher-hazard `vertical_stratum` with `boundary_signifier_present = false`.
- Unrated breach ticks cannot jump directly to lethal failure with `warning_ticks_emitted = 0`.

## Vertical Strata and Envelope Matrix (Anti-Collapse Baseline)

| `vertical_stratum` | `envelope_limit_axis` | `transition_signifier` | `suit_chassis_rating` | Required Outcome |
| --- | --- | --- | --- | --- |
| `SURFACE_SUNLIT` | `PRESSURE_CRUSH` | `LIGHT_DROP_BAND` | `MK0_BASIC_SHELL` | `WITHIN_RATED`; zero crush damage |
| `TWILIGHT_SHELF` | `HYPOXIA_THIN_AIR` | `LIGHT_DROP_BAND` | `MK1_REINFORCED` | `WITHIN_RATED`; rated shelf dwell stable |
| `TWILIGHT_SHELF` | `THERMAL_EXTREME` | `THERMOCLINE_SHIMMER` | `MK0_BASIC_SHELL` | `WARNING_TICK` then escalating breach damage |
| `DEEP_ABYSS_ZONE` | `PRESSURE_CRUSH` | `AUDIO_CREAK_WARNING` | `MK1_REINFORCED` | `WARNING_TICK` then progressive `BREACH_DAMAGE` |
| `DEEP_ABYSS_ZONE` | `SIGNAL_BLACKOUT` | `COMMS_STATIC_WALL` | `MK2_DEEP_ENV` | Pressure safe, comms degradation cue active |
| `EXTREME_TRENCH_FLOOR` | `PRESSURE_CRUSH` | `AUDIO_CREAK_WARNING` | `MK0_BASIC_SHELL` | Severe `BREACH_DAMAGE`; zero-damage dwell rejected |
| `EXTREME_TRENCH_FLOOR` | `THERMAL_EXTREME` | `THERMOCLINE_SHIMMER` | `MK2_DEEP_ENV` | `WARNING_TICK` emitted before thermal breach |
| `EXTREME_TRENCH_FLOOR` | `PRESSURE_CRUSH` | `AUDIO_CREAK_WARNING` | `MK3_EXTREME_RIG` | `WITHIN_RATED`; extreme trench dwell stabilized |

## Acceptance Criteria

1. Stratum table binds all four depth/elevation bands to explicit `envelope_limit_axis`, sensory `transition_signifier`, and `suit_chassis_rating` gates.
2. Every stratum boundary lists at least one sensory transition signifier (`boundary_signifier_present = true`); invisible-wall gating fails the gate.
3. Exceeding a suit's rated envelope emits non-zero `WARNING_TICK` signals prior to lethal breach failure.
4. `MK0_BASIC_SHELL` takes progressive damage in `EXTREME_TRENCH_FLOOR`, while `SURFACE_SUNLIT` never emits deep crush damage.

## Pre-Code Verification Checks

- Envelope test confirms `MK0_BASIC_SHELL` takes progressive damage (`dwell_damage_per_tick > 0`) in `EXTREME_TRENCH_FLOOR`.
- Baseline test confirms `SURFACE_SUNLIT` produces zero `PRESSURE_CRUSH` damage across all chassis ratings.
- Signifier test confirms every stratum boundary maps to at least one non-empty `transition_signifier`.
- Warning test confirms `warning_ticks_emitted > 0` before any lethal breach state resolves.
