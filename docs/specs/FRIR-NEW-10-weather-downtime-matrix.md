# FRIR-NEW-10: Seasonal Weather Travel Delays and Inn/Town Downtime Loops

Owner ticket: `FRIR-NEW-10` (4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Cross-references: `MANA-ECON-01`, `assets/coverage/settlements.json`, `docs/lanes/LANE-C-WORLD-MOBS-ECONOMY-SPECS.md`, `docs/lanes/LANE-I-SITES-RUINS-CAMPS-TOWNS-ECOSYSTEMS.md`.

## Orthogonal Axes and Exact Member Enums

- `delay_cause`: `WINTER_SNOW_PASS`, `MONSOON_MUD_FLOOD`, `BRIDGE_STRUCTURAL_REPAIR`, `HIGH_WIND_FERRY_HOLD`
- `downtime_duration`: `OVERNIGHT_HOLD`, `DAYS_2_TO_5`, `WEEK_PLUS_BLOCKADE`, `SEASONAL_STRANDING`
- `town_hospitality_state`: `WARM_ABUNDANT`, `CROWDED_RATIONED`, `SUSPICIOUS_CLOSED`, `FESTIVAL_OVERPRICED`
- `inn_activity_verb`: `REPAIR_AND_MAINTAIN`, `LOCAL_ERRAND_WORK`, `ARCHIVE_STUDY_READ`, `QUIET_SOCIAL_BONDS`

## Illegal-Combo Guardrails

- `SEASONAL_STRANDING` cannot resolve at zero lodging or ration cost without explicit shelter/foraging actions.
- `SUSPICIOUS_CLOSED` cannot award free `WARM_ABUNDANT` hospitality perks.
- `WEEK_PLUS_BLOCKADE` deducts real daily coin and perishable supply upkeep; empty skip-time fades are disallowed.

## Weather Delay and Downtime Activity Matrix (Anti-Collapse Baseline)

| `delay_cause` | Typical `downtime_duration` | `town_hospitality_state` | Favored `inn_activity_verb` | Upkeep / State Delta |
| --- | --- | --- | --- | --- |
| `WINTER_SNOW_PASS` | `SEASONAL_STRANDING` | `CROWDED_RATIONED` | `QUIET_SOCIAL_BONDS` | Inflated bed fee; daily fuel/ration draw |
| `MONSOON_MUD_FLOOD` | `WEEK_PLUS_BLOCKADE` | `WARM_ABUNDANT` | `REPAIR_AND_MAINTAIN` | Standard lodging; moisture gear repair |
| `BRIDGE_STRUCTURAL_REPAIR` | `DAYS_2_TO_5` | `FESTIVAL_OVERPRICED` | `LOCAL_ERRAND_WORK` | High fee offset by errand coin + rumors |
| `HIGH_WIND_FERRY_HOLD` | `OVERNIGHT_HOLD` | `SUSPICIOUS_CLOSED` | `ARCHIVE_STUDY_READ` | Minimal access; quiet reading/notes delta |
