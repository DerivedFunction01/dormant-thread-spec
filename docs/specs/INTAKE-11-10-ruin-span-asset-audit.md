# INTAKE-11-10: Ruin Elapsed-History Span, Unique Asset, and Ideology Book Audit

Owner ticket: `INTAKE-11-10` (`unchallenged_dimension`, `unrated` awaiting triage). Status: `implemented_unverified`.
Source checklist: `PROP-CHK-09`.

## Required Audit Checks (`RUIN-01`..`RUIN-09`)

| Check Axis | Required Field(s) | Pass Condition |
| --- | --- | --- |
| Elapsed-history span | `epoch_start_year`, `epoch_end_year` | Explicit integer years with `epoch_end_year >= epoch_start_year` across every ruin ID (`RUIN-01`..`RUIN-09`) |
| Per-location unique assets | `location_id`, `unique_asset_ids` | Non-empty unique ID list with zero duplicate IDs shared across distinct locations |
| Competing-ideology books | `ideology_book_ids`, `ideology_coverage_floor` | Count of distinct competing-ideology texts meets or exceeds the declared floor (`>= 2` unless exempted) |

## Invariants

- Omitted span fields, duplicate location asset IDs, or ideology counts below the declared floor fail closed during world audit.
