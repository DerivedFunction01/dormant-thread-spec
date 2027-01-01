# MUSH-NEW-08: Act 2+ Human Caravan, Draft-Beast/Mount Care, Roadside Inn and Ration Logistics

Owner ticket: `MUSH-NEW-08` (4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Cross-references: `FRIR-NEW-10`, `MUSH-NEW-04`, `assets/coverage/mobility.json`, `docs/lanes/LANE-D-MOBILITY-VEHICLES-FAUNA.md`.

## Orthogonal Axes and Exact Member Enums

- `TransportUnit`: `FOOT_PACK_COLUMN`, `MULE_CART_SINGLE`, `COVERED_WAGON_TEAM`, `ARMORED_GUILD_TRAIN`
- `RoadWeatherState`: `DRY_PACKED_ROAD`, `MUDDY_RUT_DRAG`, `BLIZZARD_STALL`, `HEAT_WATER_DRAIN`
- `StopoverType`: `OPEN_WILD_CAMP`, `ROADSIDE_WAYSTATION`, `WALLED_MARKET_TOWN`, `ABANDONED_SHELTER`
- `SupplyHealth`: `FULL_FRESH`, `LOW_FODDER_OR_WATER`, `SPOILED_RATION_RISK`, `BROKEN_AXLE_OR_LAME`

## Illegal-Combo Guardrails

- `COVERED_WAGON_TEAM` cannot cross deep `MUDDY_RUT_DRAG` at `DRY_PACKED_ROAD` speeds with zero fatigue.
- `ABANDONED_SHELTER` cannot automatically supply fresh draft fodder without scavenging.
- Zero-cost instant repair at `OPEN_WILD_CAMP` without spare parts is rejected.

## Caravan Travel and Stopover Logistics Matrix (Anti-Collapse Baseline)

| `TransportUnit` | `RoadWeatherState` | `StopoverType` | `SupplyHealth` | Logistics Rule |
| --- | --- | --- | --- | --- |
| `FOOT_PACK_COLUMN` | `DRY_PACKED_ROAD` | `WALLED_MARKET_TOWN` | `FULL_FRESH` | Baseline speed; full trade/repair/rest access |
| `MULE_CART_SINGLE` | `HEAT_WATER_DRAIN` | `ABANDONED_SHELTER` | `LOW_FODDER_OR_WATER` | Cuts draft endurance; no auto-fodder spawn |
| `COVERED_WAGON_TEAM` | `MUDDY_RUT_DRAG` | `ROADSIDE_WAYSTATION` | `BROKEN_AXLE_OR_LAME` | Forces stopover repair ticks and drag penalty |
| `ARMORED_GUILD_TRAIN` | `BLIZZARD_STALL` | `OPEN_WILD_CAMP` | `SPOILED_RATION_RISK` | Cargo jettison or spare parts required |
