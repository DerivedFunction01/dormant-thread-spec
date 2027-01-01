# MUSH-NEW-11: Catastrophic Displacement, Refugee-Column Triage, Missing-Person Reunion and Resettlement Arcs

Owner ticket: `MUSH-NEW-11` (4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Cross-references: `WORLD-SIM-MORTALITY-01`, `MUSH-NEW-09`, `assets/coverage/settlements.json`, `docs/lanes/LANE-C-WORLD-MOBS-ECONOMY-SPECS.md`, `docs/lanes/LANE-I-SITES-RUINS-CAMPS-TOWNS-ECOSYSTEMS.md`.

## Orthogonal Axes and Exact Member Enums

- `DisasterPhase`: `IMMEDIATE_EVACUATION`, `ROAD_COLUMN_TRIAGE`, `CAMP_STABILIZATION`, `LONG_TERM_RESETTLE`
- `DisplacedStatus`: `INTACT_FAMILY_UNIT`, `SEPARATED_MISSING`, `INJURED_DEPENDENT`, `UNACCOMPANIED_YOUTH`
- `HostReception`: `OPEN_AID_WELCOMING`, `STRAINED_RATION_QUOTA`, `XENOPHOBIC_PUSHBACK`, `EXPLOITATIVE_LABOR`
- `LeadFreshness`: `VERIFIED_RECENT`, `STALE_MULTI_WEEK`, `CONFLICTING_RUMOR`, `LOST_COLD_CASE`

## Illegal-Combo Guardrails

- `IMMEDIATE_EVACUATION` cannot jump directly to completed `LONG_TERM_RESETTLE` housing without transit/camp phases.
- `EXPLOITATIVE_LABOR` cannot emit `OPEN_AID_WELCOMING` trust bonuses.
- Missing-person leads MUST decay over elapsed ticks unless corroborated; `STALE_MULTI_WEEK` degrades reunion certainty.

## Displacement Triage and Reunion Matrix (Anti-Collapse Baseline)

| `DisasterPhase` | `DisplacedStatus` | `HostReception` | `LeadFreshness` | Triage / Reunion Rule |
| --- | --- | --- | --- | --- |
| `IMMEDIATE_EVACUATION` | `INTACT_FAMILY_UNIT` | `OPEN_AID_WELCOMING` | `VERIFIED_RECENT` | Ordered transition required before resettlement |
| `ROAD_COLUMN_TRIAGE` | `INJURED_DEPENDENT` | `STRAINED_RATION_QUOTA` | `STALE_MULTI_WEEK` | Ration deficits + degraded reunion certainty |
| `CAMP_STABILIZATION` | `SEPARATED_MISSING` | `XENOPHOBIC_PUSHBACK` | `CONFLICTING_RUMOR` | Couples to `MUSH-NEW-09` rumor hop decay |
| `LONG_TERM_RESETTLE` | `UNACCOMPANIED_YOUTH` | `EXPLOITATIVE_LABOR` | `LOST_COLD_CASE` | Zero welcoming trust bonus; exploitation flagged |
