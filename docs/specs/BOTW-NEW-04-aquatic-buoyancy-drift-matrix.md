# BOTW-NEW-04: Aquatic Buoyancy, Current Drift, Water-Depth Gate and Submersion Recovery

Owner ticket: `BOTW-NEW-04` (4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Cross-references: `SUBN-NEW-04`, `assets/coverage/physics.json`, `docs/lanes/LANE-D-MOBILITY-VEHICLES-FAUNA.md`, `docs/lanes/LANE-A-HARDWARE-COMPUTE-SPECS.md`.

## Orthogonal Axes and Exact Member Enums

- `depth_band`: `DRY_BANK`, `WADING_KNEE`, `SWIM_DEEP`, `SUBMERGED_TRENCH`
- `seal_rating`: `UNSEALED_EXPOSED`, `SPLASH_RESISTANT`, `PRESSURE_RATED_LIGHT`, `DEEP_SEAL_CHASSIS`
- `current_regime`: `STILL_POOL`, `MODERATE_STREAM`, `RAPID_SPILLWAY`, `TIDAL_RIP`
- `recovery_outcome`: `CLEAN_FORD_CROSS`, `DOWNSTREAM_DRIFT_LAND`, `SEAL_INGRESS_FAULT`, `EMERGENCY_BUOY_RESCUE`

## Illegal-Combo Guardrails

- `UNSEALED_EXPOSED` in `SUBMERGED_TRENCH` cannot yield zero-fault `CLEAN_FORD_CROSS`.
- `DRY_BANK` cannot trigger `SEAL_INGRESS_FAULT` from water depth alone.
- `RAPID_SPILLWAY` MUST displace actor coordinates downstream along the flow vector rather than hitting an invisible wall.

## Aquatic Traversal and Submersion Recovery Matrix (Anti-Collapse Baseline)

| `depth_band` | `seal_rating` | `current_regime` | `recovery_outcome` | Physics / Recovery Rule |
| --- | --- | --- | --- | --- |
| `WADING_KNEE` | `SPLASH_RESISTANT` | `STILL_POOL` | `CLEAN_FORD_CROSS` | Zero ingress; nominal stamina tick |
| `SWIM_DEEP` | `PRESSURE_RATED_LIGHT` | `RAPID_SPILLWAY` | `DOWNSTREAM_DRIFT_LAND` | Displaces downstream to alternate shore node |
| `SUBMERGED_TRENCH` | `UNSEALED_EXPOSED` | `MODERATE_STREAM` | `SEAL_INGRESS_FAULT` | Mandatory fault + energy/stamina drain |
| `SUBMERGED_TRENCH` | `DEEP_SEAL_CHASSIS` | `TIDAL_RIP` | `EMERGENCY_BUOY_RESCUE` | Safe shoreline recovery with cost penalty |
