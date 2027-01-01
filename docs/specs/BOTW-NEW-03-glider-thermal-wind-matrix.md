# BOTW-NEW-03: Glider, Thermal Updraft and Wind-Vector Aerial Traversal Coupling

Owner ticket: `BOTW-NEW-03` (4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Cross-references: `BOTW-NEW-10`, `assets/coverage/mobility.json`, `assets/coverage/physics.json`, `docs/lanes/LANE-D-MOBILITY-VEHICLES-FAUNA.md`.

## Orthogonal Axes and Exact Member Enums

- `airframe_mode`: `STOWED_FALL`, `BASIC_GLIDE_CHUTE`, `RIGID_WING_TRIM`, `EMERGENCY_DEPLOY`
- `thermal_source`: `NONE_STILL_AIR`, `SOLAR_CLIFF_UPDRAFT`, `GRASSFIRE_PLUME`, `VENT_GEYSER_COLUMN`
- `payload_mass_band`: `LIGHT_RECON`, `NOMINAL_LOAD`, `HEAVY_SALVAGE`, `OVERLOAD_UNSAFE`
- `flight_outcome`: `EXTENDED_RANGE_GLIDE`, `HOLD_ALTITUDE_SOAR`, `HARD_LANDING_DAMAGE`, `STALL_COLLAPSE`

## Illegal-Combo Guardrails

- `OVERLOAD_UNSAFE` cannot achieve `HOLD_ALTITUDE_SOAR` in `NONE_STILL_AIR`.
- `STOWED_FALL` cannot record `EXTENDED_RANGE_GLIDE` distance.
- `HEAVY_SALVAGE` MUST sink faster than `LIGHT_RECON` on identical airframe; hard landings apply damage scaled by impact velocity.

## Aerial Traversal and Thermal Lift Matrix (Anti-Collapse Baseline)

| `airframe_mode` | `thermal_source` | `payload_mass_band` | `flight_outcome` | Coupling Rule |
| --- | --- | --- | --- | --- |
| `RIGID_WING_TRIM` | `VENT_GEYSER_COLUMN` | `LIGHT_RECON` | `HOLD_ALTITUDE_SOAR` | Positive net climb in strong column |
| `BASIC_GLIDE_CHUTE` | `GRASSFIRE_PLUME` | `NOMINAL_LOAD` | `EXTENDED_RANGE_GLIDE` | Rideable updraft tied to BOTW-NEW-10 wind vector |
| `EMERGENCY_DEPLOY` | `NONE_STILL_AIR` | `HEAVY_SALVAGE` | `HARD_LANDING_DAMAGE` | Velocity-scaled landing damage |
| `STOWED_FALL` | `NONE_STILL_AIR` | `OVERLOAD_UNSAFE` | `STALL_COLLAPSE` | Zero glide credit; immediate fall trajectory |
