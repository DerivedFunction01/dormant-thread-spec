# GOV-A16: Per-Zone Decoupled Regional Arc & State-Delta Coverage

Owner ticket: `GOV-A16` (`creative_starvation`, `unrated` awaiting triage). Status: `implemented_unverified`.
Target coverage surface: `assets/coverage/zones.json` and `pillar_breadth_audit` coverage-grading leg (Doc A `T3-FACTION-01`).

## Required Zone Coverage Fields

| Field | Type | Rule |
| --- | --- | --- |
| `zone_id` | string | Must match canonical zone ID |
| `decoupled_regional_arcs_count` | integer | Count of independent regional arcs active in this zone (`>= 0`) |
| `arc_ids` | string[] | Explicit IDs of those arcs (no dangling references) |
| `state_deltas` | string[] | Declared world/faction state deltas emitted by those arcs |

## Invariants

- `len(arc_ids)` MUST equal `decoupled_regional_arcs_count` on every zone cell.
- Zones declaring `decoupled_regional_arcs_count == 0` remain valid only with an explicit rationale token; omitted fields fail closed in coverage grading.
