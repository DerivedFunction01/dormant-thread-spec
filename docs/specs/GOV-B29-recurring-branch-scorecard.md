# GOV-B29: Recurring Branch Scorecard per Cohesion Axis

Owner ticket: `GOV-B29` (`unchallenged_dimension`, `unrated` awaiting triage). Status: `implemented_unverified`.
Related ticket: `GOV-B27` (Doc B section 3).

## Scorecard Record Schema

| Field | Type | Meaning |
| --- | --- | --- |
| `scorecard_id` | string | Unique pass identifier (`branch@sha-passN`) |
| `branch_ref` | string | Active branch being evaluated |
| `evaluated_commit` | string | Exact SHA evaluated |
| `axis_scores` | object (`axis -> PASS|DRIFT|BLOCK`) | Per-axis cohesion grade across all six perspective axes |
| `blocking_axes` | string[] | Explicit list of axes graded `BLOCK` |
| `merge_decision` | enum (`PROMOTE|HOLD|REJECT`) | Derived merge decision record |

## Invariants

- Every active branch MUST carry a periodic scorecard record before merge promotion.
- If `blocking_axes` is non-empty, `merge_decision` MUST NOT be `PROMOTE`.
