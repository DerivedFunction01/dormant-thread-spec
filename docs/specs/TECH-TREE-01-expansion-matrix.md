# TECH-TREE-01: Full Tech-Tree Graph Expansion (5-Axis Prerequisite Matrix)

Owner ticket: `TECH-TREE-01` (5-axis matrix: 4 x 4 x 4 x 4 x 4 = 1024 prerequisite contexts). Status: `implemented_unverified`.
Cross-references: `graph/storyline.json` (`tech_tree_graph` 7 bare seeds), `docs/lanes/LANE-H-CRAFTING-EXPERIMENTATION-RECIPES.md` (`MANA-DISC-01`), `docs/lanes/LANE-B-RUNE-MAGIC-SPEC.md` (`MANA-AMMO-01`), `MANA-ECON-01` (`LANE-C`), `CAST-HUMAN-01` (`LANE-E`).

## Orthogonal Axes and Exact Member Enums

- `station_tier`: `FIELD_IMPROVISED`, `BENCH_SEALED`, `WORKSHOP_CALIBRATED`, `FOUNDRY_GUILD_GRADE`
- `power_tier`: `BATTERY_SOLO`, `RELAY_TRICKLE`, `SOLAR_ARRAY_FIXED`, `POD_DOCK_HIGH_DRAW`
- `chassis_tier`: `LIGHT_SCOUT_FRAME`, `STANDARD_PRIME_BODY`, `SHIELDED_FARADAY_RIG`, `HEAVY_HAULER_FRAME`
- `pod_fleet_tier`: `POD_LINK_DARK`, `SINGLE_POD_DEGRADED`, `NOMINAL_POD_TIER_0`, `MULTI_POD_MESH`
- `sal07_offload_state`: `OFFLOAD_NONE`, `PARTIAL_LOG_SHED`, `COMPUTE_OFFLOADED`, `EMERGENCY_DUMP_LOCKED`

## Illegal-Combo Guardrails

- `FOUNDRY_GUILD_GRADE` recipes cannot execute on `BATTERY_SOLO` without an intermediate `power_tier` upgrade.
- `COMPUTE_OFFLOADED` cannot satisfy blueprints requiring onboard protected firmware verification.
- Tech-tree DAG must remain strictly acyclic (`0` cycles) with `0` orphan blueprints lacking a `LANE-H` recipe link or `LANE-B` spell link.

## Expanded Blueprint Cost and Prerequisite Matrix

| Node ID | Prereq Root | `station_tier` | `power_tier` | `chassis_tier` | `pod_fleet_tier` | `sal07_offload_state` | Wh | kg | Material Inputs | Cross-Ref |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `TT-NODE-08-CHALK-SEAL` | Root seed | `FIELD_IMPROVISED` | `BATTERY_SOLO` | `LIGHT_SCOUT_FRAME` | `POD_LINK_DARK` | `OFFLOAD_NONE` | `18.0` | `0.8` | `2` chalk sticks, `1` resin vial | `LANE-H` / `LANE-B` |
| `TT-NODE-09-AMMO-SLEEVE` | `TT-NODE-08-CHALK-SEAL` | `BENCH_SEALED` | `RELAY_TRICKLE` | `STANDARD_PRIME_BODY` | `SINGLE_POD_DEGRADED` | `PARTIAL_LOG_SHED` | `42.0` | `1.4` | `1` host cartridge, `3` crystal dust | `LANE-B` (`MANA-AMMO-01`) |
| `TT-NODE-10-FARADAY-BUS` | `TT-NODE-09-AMMO-SLEEVE` | `WORKSHOP_CALIBRATED` | `SOLAR_ARRAY_FIXED` | `SHIELDED_FARADAY_RIG` | `NOMINAL_POD_TIER_0` | `OFFLOAD_NONE` | `95.0` | `3.6` | `2` copper coils, `4` ceramic tiles | `LANE-H` (`MANA-DISC-01`) |
| `TT-NODE-11-RELAY-KILN` | `TT-NODE-10-FARADAY-BUS` | `FOUNDRY_GUILD_GRADE` | `POD_DOCK_HIGH_DRAW` | `HEAVY_HAULER_FRAME` | `MULTI_POD_MESH` | `COMPUTE_OFFLOADED` | `240.0` | `8.5` | `6` kiln bricks, `2` relay cores | `LANE-C` (`MANA-ECON-01`) |

## Anti-Collapse Tier Gate Rule

Lower-tier surplus cannot bypass `FOUNDRY_GUILD_GRADE` or `POD_DOCK_HIGH_DRAW` gates without explicit conversion costs and intermediate station/power upgrades.
