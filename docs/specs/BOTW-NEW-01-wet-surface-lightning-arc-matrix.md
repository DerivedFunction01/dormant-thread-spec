# BOTW-NEW-01: Wet-Surface, Lightning and Conductive-Gear Arc Coupling

Owner ticket: `BOTW-NEW-01` (4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Cross-references: `NOISE-SIG-01`, `assets/coverage/physics.json`, `docs/lanes/LANE-A-HARDWARE-COMPUTE-SPECS.md`, `docs/lanes/LANE-J-COMBAT-STEALTH-DETECTION.md`.

## Orthogonal Axes and Exact Member Enums

- `surface_wetness_state`: `DRY_INSULATED`, `DAMP_MIST`, `RAIN_SOAKED`, `STANDING_PUDDLE`
- `actor_conductor_profile`: `NON_CONDUCTIVE_ONLY`, `LIGHT_METAL_TOOL`, `HEAVY_METAL_LOADOUT`, `GROUNDED_LIGHTNING_ROD`
- `charge_regime`: `CLEAR_AMBIENT`, `BUILDING_STATIC`, `ACTIVE_STRIKE_WINDOW`, `POST_DISCHARGE_COOL`
- `arc_target_outcome`: `NO_ARC`, `SURFACE_SCATTER`, `ACTOR_SHOCK_STUN`, `WEAPON_DROP_REDIRECT`

## Illegal-Combo Guardrails

- `NON_CONDUCTIVE_ONLY` in `CLEAR_AMBIENT` cannot generate `ACTOR_SHOCK_STUN` from lightning mechanics.
- `GROUNDED_LIGHTNING_ROD` properly placed cannot leave adjacent non-conductive gear as the highest-probability strike sink.
- Telegraph ticks MUST warn during `BUILDING_STATIC` before `ACTIVE_STRIKE_WINDOW` so players can drop or swap conductive gear.

## Arc Targeting and Mitigation Matrix (Anti-Collapse Baseline)

| `surface_wetness_state` | `actor_conductor_profile` | `charge_regime` | `arc_target_outcome` | Physics Rule |
| --- | --- | --- | --- | --- |
| `DRY_INSULATED` | `NON_CONDUCTIVE_ONLY` | `CLEAR_AMBIENT` | `NO_ARC` | Zero lightning hazard |
| `RAIN_SOAKED` | `HEAVY_METAL_LOADOUT` | `ACTIVE_STRIKE_WINDOW` | `ACTOR_SHOCK_STUN` | Direct strike unless gear dropped |
| `STANDING_PUDDLE` | `LIGHT_METAL_TOOL` | `ACTIVE_STRIKE_WINDOW` | `WEAPON_DROP_REDIRECT` | Dropped metal sinks discharge safely |
| `DAMP_MIST` | `GROUNDED_LIGHTNING_ROD` | `POST_DISCHARGE_COOL` | `SURFACE_SCATTER` | Resets strike counter cleanly |
