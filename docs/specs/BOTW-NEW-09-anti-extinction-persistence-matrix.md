# BOTW-NEW-09: Anti-Extinction Harvest Floors, Defeated-Apex Permanence and Anchor Persistence Matrix

Owner ticket: `BOTW-NEW-09` (4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Cross-references: `SALVAGE-ECON-01`, `BESTIARY-WIRE-01`, `assets/coverage/bestiary.json`, `docs/lanes/LANE-G-SYSTEMIC-FLORA-ECOLOGY.md`, `docs/lanes/LANE-F-BESTIARY-ECOLOGY-ITEM-CATALOG.md`.

## Orthogonal Axes and Exact Member Enums

- `entity_persistence_class`: `RENEWABLE_FLORA_MIN`, `COMMON_FAUNA_POP`, `UNIQUE_APEX_BOSS`, `KEY_WORLD_ANCHOR`
- `harvest_depletion_band`: `ABUNDANT_FULL`, `THINNED_HALF`, `FLOOR_PROTECTED`, `EXTINCT_LOCAL`
- `reset_trigger`: `NO_RESET_PERMANENT`, `DAILY_MINOR_TICK`, `SEASONAL_CYCLE`, `PLAYER_EXPLICIT_RESET`
- `persistence_outcome`: `FULL_REGROW`, `SLOW_RECOVERY_FLOOR`, `PERMANENT_SCAR_MARKER`, `LOCKED_DEPLETED`

## Illegal-Combo Guardrails

- `UNIQUE_APEX_BOSS` cannot trigger `DAILY_MINOR_TICK` respawn.
- `KEY_WORLD_ANCHOR` cannot enter `EXTINCT_LOCAL` under casual harvesting.
- Defeated `UNIQUE_APEX_BOSS` entries MUST leave `PERMANENT_SCAR_MARKER` records; `RENEWABLE_FLORA_MIN` recovers from `FLOOR_PROTECTED`.

## Persistence and Anti-Extinction Matrix (Anti-Collapse Baseline)

| `entity_persistence_class` | `harvest_depletion_band` | `reset_trigger` | `persistence_outcome` | Persistence Rule |
| --- | --- | --- | --- | --- |
| `RENEWABLE_FLORA_MIN` | `FLOOR_PROTECTED` | `SEASONAL_CYCLE` | `SLOW_RECOVERY_FLOOR` | Prevents crafting material soft-lock |
| `COMMON_FAUNA_POP` | `THINNED_HALF` | `DAILY_MINOR_TICK` | `FULL_REGROW` | Standard population replenishment |
| `UNIQUE_APEX_BOSS` | `EXTINCT_LOCAL` | `NO_RESET_PERMANENT` | `PERMANENT_SCAR_MARKER` | Prevents infinite farming; marks world scar |
| `KEY_WORLD_ANCHOR` | `ABUNDANT_FULL` | `PLAYER_EXPLICIT_RESET` | `LOCKED_DEPLETED` | Protected from casual harvesting depletion |
