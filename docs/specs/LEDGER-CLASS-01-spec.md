# LEDGER-CLASS-01: Ledger Finding-Class Completeness Contract

Owner ticket: `LEDGER-CLASS-01` (`defect`, `unrated` awaiting triage). Status: `implemented_unverified`.
Source: `blind reconciliation 2027-01-01, F-04`.

## Required Field & Reconciliation Rules

| Check | Requirement | Failure Action |
| --- | --- | --- |
| `CE-05` required fields | `id`, `state`, `title`, and `finding_class` (non-empty string) | Block ledger validation on any classless row |
| `STATUS.md` tally parity | `sum(by_class) == total_rows == sum(by_state)` | Fail regeneration on mismatch |
| Legacy row cure | Assign explicit `finding_class` to `ACTIVEAAF-01` | Removes the `356` vs `357` by-class discrepancy |

## Invariants

- Every row in `ledger/defects.jsonl` MUST carry an explicit `finding_class` value.
- No tally generator may silently skip rows missing `finding_class` or legacy `type`.
