# BOTW-NEW-10: Shared 2D Wind-Vector Propagation for Fire, Smoke, Scent and Rain Masking

Owner ticket: `BOTW-NEW-10` (4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Cross-references: `NOISE-SIG-01`, `assets/coverage/physics.json`, `docs/lanes/LANE-J-COMBAT-STEALTH-DETECTION.md`, `docs/lanes/LANE-G-SYSTEMIC-FLORA-ECOLOGY.md`.

## Orthogonal Axes and Exact Member Enums

- `wind_bearing_sector`: `CALM_OMNI`, `NORTH_DOWNWIND`, `EAST_CROSSWIND`, `SHIFTING_GUST`
- `wind_speed_band`: `STILL_0_TO_2`, `BREEZE_3_TO_8`, `GALE_9_TO_18`, `STORM_18_PLUS`
- `carried_medium`: `BRUSH_FIRE`, `SIGNAL_SMOKE`, `PREY_SCENT_PLUME`, `SPORE_OR_ASH`
- `propagation_effect`: `LOCAL_CONTAINED`, `LEEWARD_CORRIDOR`, `WIDE_PLUME_DISPERSE`, `RAIN_WASH_MASKED`

## Illegal-Combo Guardrails

- `STILL_0_TO_2` cannot emit extreme long-range `LEEWARD_CORRIDOR` fire jump distances.
- `BRUSH_FIRE` cannot expand unchecked under heavy `STORM_18_PLUS` rain-wash suppression without sheltered fuel.
- Rotating `wind_bearing_sector` MUST coherently flip fire spread, smoke drift, scent detection, and thermal updraft plumes together on one shared 2D wind-vector field.

## Shared Wind-Vector Propagation Matrix (Anti-Collapse Baseline)

| `wind_bearing_sector` | `wind_speed_band` | `carried_medium` | `propagation_effect` | Propagation Rule |
| --- | --- | --- | --- | --- |
| `CALM_OMNI` | `STILL_0_TO_2` | `SIGNAL_SMOKE` | `LOCAL_CONTAINED` | Tight radial column; zero long-range jump |
| `NORTH_DOWNWIND` | `BREEZE_3_TO_8` | `PREY_SCENT_PLUME` | `LEEWARD_CORRIDOR` | Shifts scent detection downwind coherently |
| `EAST_CROSSWIND` | `GALE_9_TO_18` | `SPORE_OR_ASH` | `WIDE_PLUME_DISPERSE` | Broad lateral drift matching vector parity |
| `SHIFTING_GUST` | `STORM_18_PLUS` | `BRUSH_FIRE` | `RAIN_WASH_MASKED` | Rain suppresses spread and masks scent radius |
