# BOTW-NEW-01: Wet-Surface, Lightning and Conductive-Gear Arc Coupling

Owner ticket: `BOTW-NEW-01` (P1, blocking, 4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Seed basis: Breath of the Wild. Dependencies: `NOISE-SIG-01`.
Anchors: `docs/lanes/LANE-A-HARDWARE-COMPUTE-SPECS.md:1523`, `docs/lanes/LANE-J-COMBAT-STEALTH-DETECTION.md:532`, `assets/coverage/physics.json:1`.

## Orthogonal Axes and Exact Member Enums

- `surface_wetness_state`: `DRY_INSULATED`, `DAMP_MIST`, `RAIN_SOAKED`, `STANDING_PUDDLE`
- `actor_conductor_profile`: `NON_CONDUCTIVE_ONLY`, `LIGHT_METAL_TOOL`, `HEAVY_METAL_LOADOUT`, `GROUNDED_LIGHTNING_ROD`
- `charge_regime`: `CLEAR_AMBIENT`, `BUILDING_STATIC`, `ACTIVE_STRIKE_WINDOW`, `POST_DISCHARGE_COOL`
- `arc_target_outcome`: `NO_ARC`, `SURFACE_SCATTER`, `ACTOR_SHOCK_STUN`, `WEAPON_DROP_REDIRECT`

Cardinality check: 4 x 4 x 4 x 4 = 256 addressable states.

## Schema Contract (Physics Coupling Record Fields)

Each evaluated atmospheric-charge tick references unified EM/acoustic field parameters owned by `NOISE-SIG-01` and `assets/coverage/physics.json` rather than restating numeric constants in prose:

- `surface_wetness_state`: enum member from `surface_wetness_state`
- `actor_conductor_profile`: enum member from `actor_conductor_profile`
- `charge_regime`: enum member from `charge_regime`
- `arc_target_outcome`: enum member from `arc_target_outcome`
- `direct_strike_flag`: boolean (true only when conductive actor absorbs a direct strike during `ACTIVE_STRIKE_WINDOW`)
- `telegraph_ticks_emitted`: integer >= 0 (must be > 0 during `BUILDING_STATIC` before `ACTIVE_STRIKE_WINDOW` fires)
- `strike_counter`: integer >= 0 (resets strictly to `0` upon entering `POST_DISCHARGE_COOL`)
- `sink_priority_rank`: integer >= 1 (`GROUNDED_LIGHTNING_ROD` holds highest sink priority over adjacent actors and non-conductive gear)
- `damage_class`: `NONE`, `SCATTER_MINOR`, `STUN_SEVERE`, or `REDIRECTED_GROUND`
- `guardrail_violation`: boolean (must be false for legal transitions)

## Cross-Effects

- `surface_wetness_state x actor_conductor_profile x charge_regime` deterministically governs strike probability, `arc_target_outcome`, and stun/scatter severity.
- `HEAVY_METAL_LOADOUT` during `ACTIVE_STRIKE_WINDOW` resolves to `ACTOR_SHOCK_STUN` (`direct_strike_flag = true`, `damage_class = STUN_SEVERE`) unless the player drops/swaps the metal gear before discharge, redirecting the arc to `WEAPON_DROP_REDIRECT`.
- `BUILDING_STATIC` emits explicit `telegraph_ticks_emitted > 0` cues (linked to `NOISE-SIG-01` `EM_RF_FIELD` gradient rise) so players have a deterministic window to swap to `NON_CONDUCTIVE_ONLY` or drop metal gear.
- `GROUNDED_LIGHTNING_ROD` placed in range absorbs discharge as the top-priority sink, shifting nearby targets to `SURFACE_SCATTER` or `NO_ARC`.
- `POST_DISCHARGE_COOL` resets `strike_counter = 0` cleanly and suppresses back-to-back zero-warning strikes.

## Illegal-Combo Guardrails

- `NON_CONDUCTIVE_ONLY` in `CLEAR_AMBIENT` cannot generate `ACTOR_SHOCK_STUN` from lightning mechanics (`direct_strike_flag` must be false, `arc_target_outcome = NO_ARC`).
- `GROUNDED_LIGHTNING_ROD` properly placed cannot leave adjacent `NON_CONDUCTIVE_ONLY` gear as the highest-probability strike sink.
- `ACTIVE_STRIKE_WINDOW` cannot emit a direct strike without prior `BUILDING_STATIC` telegraph ticks (`telegraph_ticks_emitted > 0`).
- Purely decorative weather where equipping versus dropping metal gear produces identical strike flags and damage fails the anti-collapse rule.

## Wet-Surface and Lightning Arc Matrix (Anti-Collapse Baseline)

| `surface_wetness_state` | `actor_conductor_profile` | `charge_regime` | Required `arc_target_outcome` | Gate Assertion |
| --- | --- | --- | --- | --- |
| `DRY_INSULATED` | `NON_CONDUCTIVE_ONLY` | `CLEAR_AMBIENT` | `NO_ARC` | Zero strike flag, zero lightning damage |
| `DAMP_MIST` | `NON_CONDUCTIVE_ONLY` | `BUILDING_STATIC` | `NO_ARC` | Telegraph emitted if metal nearby; non-conductive safe |
| `RAIN_SOAKED` | `NON_CONDUCTIVE_ONLY` | `ACTIVE_STRIKE_WINDOW` | `NO_ARC` | Swapping off metal eliminates `direct_strike_flag` |
| `RAIN_SOAKED` | `LIGHT_METAL_TOOL` | `BUILDING_STATIC` | `SURFACE_SCATTER` | Telegraph ticks warn player prior to active window |
| `RAIN_SOAKED` | `HEAVY_METAL_LOADOUT` | `ACTIVE_STRIKE_WINDOW` | `ACTOR_SHOCK_STUN` | Direct strike fires unless dropped for redirect |
| `STANDING_PUDDLE` | `HEAVY_METAL_LOADOUT` | `ACTIVE_STRIKE_WINDOW` | `WEAPON_DROP_REDIRECT` | Dropping conductive weapon redirects arc away from actor |
| `STANDING_PUDDLE` | `GROUNDED_LIGHTNING_ROD` | `ACTIVE_STRIKE_WINDOW` | `SURFACE_SCATTER` | Rod captures primary strike sink; adjacent non-conductive safe |
| `RAIN_SOAKED` | `HEAVY_METAL_LOADOUT` | `POST_DISCHARGE_COOL` | `NO_ARC` | `strike_counter` resets cleanly to `0` |

## Acceptance Criteria

1. Shared physics table maps all four axes (`surface_wetness_state`, `actor_conductor_profile`, `charge_regime`, `arc_target_outcome`) deterministically across 4 x 4 x 4 x 4 = 256 states.
2. `BUILDING_STATIC` emits explicit telegraph ticks prior to `ACTIVE_STRIKE_WINDOW` so players can swap or drop conductive gear.
3. Equipping versus dropping metal gear during rainstorms deterministically shifts `direct_strike_flag`, `arc_target_outcome`, and damage severity.
4. `POST_DISCHARGE_COOL` resets `strike_counter = 0` cleanly.

## Pre-Code Verification Checks

- Unit test confirms swapping `HEAVY_METAL_LOADOUT` to `NON_CONDUCTIVE_ONLY` eliminates `direct_strike_flag` during `ACTIVE_STRIKE_WINDOW`.
- Boundary test validates `POST_DISCHARGE_COOL` resets `strike_counter` cleanly to `0`.
- Sink-priority test confirms `GROUNDED_LIGHTNING_ROD` outranks adjacent `NON_CONDUCTIVE_ONLY` gear.
- Ambient-safety test confirms `NON_CONDUCTIVE_ONLY` in `CLEAR_AMBIENT` never produces `ACTOR_SHOCK_STUN`.
