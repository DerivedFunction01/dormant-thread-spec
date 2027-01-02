# GOV-B31: Standing Missing-Perspectives Register

Owner ticket: `GOV-B31` (`unchallenged_dimension`, `unrated` awaiting triage). Status: `implemented_unverified`.
Target landing: `pillar_breadth_audit` coverage matrix section (Doc B section 4).

## Register Entry Schema

| Field | Type | Rule |
| --- | --- | --- |
| `perspective_id` | string | Unique identifier for a perspective not yet adopted |
| `rationale` | string | Why this perspective is currently absent or deferred |
| `first_recorded_pass` | string | Pass ID where the gap was first opened |
| `last_revisited_pass` | string | Most recent pass ID confirming open/adopted/retired status |
| `status` | enum (`OPEN|ADOPTED|RETIRED`) | Lifecycle state; must be revisited every pass while `OPEN` |

## Invariants

- Gap records MUST attach to perspectives themselves, not solely to existing claims or components.
- Every pass updates `last_revisited_pass` on all `OPEN` rows; stale rows fail closed during `pillar_breadth_audit`.
