# DA-CHRON-Y05-01: Y-0.5 Abandonment Terminus and Era Reconciliation

Owner ticket: `DA-CHRON-Y05-01` (P1, `world_merger`, `blocking`). Status: `implemented_unverified`.
Target companion file: `assets/coverage/npc_backstory.json`.
Cross-references: `PREOP-BURN-IN-SIM-01`, `DT-CULTURE-LOG-RECON-01`, `LANE-I` Sec 40, `LANE-L` `DT-WLD-CHRON-01`.

## Chronology Reconciliation (`Y-0.5` Terminus vs. `elapsed_time_band`)

| Era Token | Relative Anchor | `elapsed_time_band` Mapping | Physical / Archival State |
| --- | --- | --- | --- |
| `PRE_COLLAPSE_L1` | Pre-`Y-48` | Pre-dormancy baseline | Named L1 maintenance logs, intact institutional seals |
| `Y48_BOOK03` | `Y-48` | Early collapse transition | `BOOK-03` field compilation; authored motive and trace anchor |
| `Y05_ABANDONMENT` | `Y-0.5` terminus | Terminus prior to `IMMEDIATE_T0` | Ordered evacuation/shutdown; seals set, zero sapients remaining |
| `POST_WAKE_DAYS` | `T0 + days` | `DAYS` (`IMMEDIATE_T0`) | Dust settles, seals intact, minimal fauna |
| `POST_WAKE_MONTHS` | `T0 + months` | `MONTHS` | Minor corrosion, active nesting, battery drift |
| `POST_WAKE_YEARS` | `T0 + 1-35 yr` | `YEARS` (`1-35 yr`) | Structural sag, seized actuators, high Tier 1-3 passive traces |

## Backstory Coverage Tie-In (`assets/coverage/npc_backstory.json`)

- Each populated row in `assets/coverage/npc_backstory.json` binds to a valid era token (`PRE_COLLAPSE_L1`, `Y48_BOOK03`, `Y05_ABANDONMENT`, or `POST_WAKE_*`).
- Empty placeholder slots (`19/25` historically blank) MUST be tagged with an explicit `era_anchor`, `author_role`, `motive_summary`, and `physical_trace_ref` during iterative narrative backfill rather than remaining undated.
- Reconciliation strictly preserves the Act 1 zero-sapient rule across `Y-0.5` through `POST_WAKE_YEARS`.
