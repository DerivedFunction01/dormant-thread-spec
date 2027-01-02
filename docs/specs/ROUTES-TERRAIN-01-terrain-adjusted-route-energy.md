# ROUTES-TERRAIN-01: Terrain-Adjusted Route Energy Model & Single-Owner Cleanup

Owner ticket: `ROUTES-TERRAIN-01` (`drift`, `unrated` awaiting triage). Status: `implemented_unverified`.
Target data: `assets/routes.jsonl`. Owned physics constants: `assets/constants.json` (`power_thermal_spec`).
Cross-reference: `CONSTANTS-PARITY-01`, `ADR-021`.

## Terrain-Adjusted Energy Formula

Replace flat-terrain constant burn with terrain-coupled energy draw:

- `route_energy_wh = distance_km * base_wh_per_km * terrain_factor * (1.0 + grade_penalty)`
- `terrain_factor` values align directly with the travel-time multiplier already carried on each route record so energy and duration never diverge silently.
- Remove duplicated `power_thermal_spec` fields from per-record `route_state` objects; reference `assets/constants.json` directly by key name.

## Terrain Factor Reference Table

| Terrain Class | Energy Multiplier (`terrain_factor`) | Notes |
| --- | --- | --- |
| `packed_trail` / `flat_road` | `1.00` | Nominal flat-terrain baseline |
| `gravel` / `light_brush` | `1.20` | Moderate rolling resistance |
| `mud` / `shallow_silt` | `1.55` | High traction loss; matches slower travel time |
| `steep_rock` / `scree` | `1.85` | Elevated torque draw; check thermal limits |

## Invariants

- Every record in `assets/routes.jsonl` MUST reference `assets/constants.json` keys rather than restating raw power/thermal constants inside `route_state`.
- Route energy MUST scale monotonically with terrain difficulty and distance (`energy_wh > flat_baseline_wh` whenever `terrain_factor > 1.0`).
