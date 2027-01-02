# CHAL-05: Completeness Audit Explicit Step & Cadence Contract

Owner ticket: `CHAL-05` (`missing_component`, `unrated` awaiting triage). Status: `implemented_unverified`.
Source: `loop-shape challenge 2027-01-01, F-06`.

## Role Assignment & Cadence

| Field | Value / Rule |
| --- | --- |
| Carrying role | `meta_audit` (single-owner execution; `verifier` consumes read-only) |
| Declared cadence | Every forced-gate round (`forced_gate_cadence_rounds = 6`) and before any milestone promotion |
| Output artifact | Dated completeness audit record listing checked dimensions, gaps, and owner tickets |

## Invariants

- The completeness audit MUST be executed as an explicit step inside `meta_audit`, not merely listed in skill metadata.
- Promoting a milestone without a current completeness audit record fails closed.
