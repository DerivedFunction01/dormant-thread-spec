# BEGIN-04: Act 4 Sizing Derivation Procedure (No Invented Numbers)

Owner ticket: `BEGIN-04` (`defect`, `unrated` awaiting triage). Status: `implemented_unverified`.
Interim governing surface: loop config dispatch block (precedence, aging weight, anti-starvation bound).

## Telemetry Inputs & Derived Fields

| Field | Derivation Rule | Minimum Sample |
| --- | --- | --- |
| `task_length_p50` | 50th percentile of completed task wall-clock duration (seconds) from live round logs | `N >= 10` completed tasks |
| `task_length_p90` | 90th percentile of completed task wall-clock duration (seconds) from live round logs | `N >= 10` completed tasks |
| `horizon_read` | `ceil(task_length_p90 * 1.5)` rounded up to nearest schedule interval | Derived strictly after `p90` |

## Invariants

- Never populate `task_length_p50`, `task_length_p90`, or `horizon_read` with estimated or synthetic constants prior to telemetry collection.
- Every Act 4 sizing amendment MUST cite the source round window, sample count `N`, and exact derivation command.
