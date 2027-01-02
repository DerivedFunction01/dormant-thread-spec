# LOCKED-RULINGS-REBUILD-01: Five-of-Five Owning-Surface Verification (`PROP-CHK-08`)

Owner ticket: `LOCKED-RULINGS-REBUILD-01` (`defect`, `unrated` awaiting triage). Status: `implemented_unverified`.
Authority: `ADR-021`, `DATA-CHECKER-REPORT T4`.

## Replaced Check Design

| Dimension | Legacy Check (Retired) | Rebuilt Contract (`PROP-CHK-08`) |
| --- | --- | --- |
| Corpus scope | Concatenated corpus substring scan | Exact owning surface file and structured field per ruling |
| Matching rule | Disjunctive keywords (incidental word matches) | Exact ruled value assertion against owning surface key |
| Pass threshold | 4 of 5 | 5 of 5 (all five locked rulings required) |

## Invariants

- Every locked ruling check MUST bind to a single owning `path` and structured `field` (or exact anchored statement).
- Zero incidental-substring fallback: any missing owning surface, wrong ruled value, or failing leg exits non-zero.
