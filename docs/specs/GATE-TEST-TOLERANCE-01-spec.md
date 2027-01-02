# GATE-TEST-TOLERANCE-01: Repo-Wide Gate Test Tolerance Contract

Owner ticket: `GATE-TEST-TOLERANCE-01` (`governance`, `unrated` awaiting triage). Status: `implemented_unverified`.
Source: `blind reconciliation 2027-01-01, F-16`.

## Tolerance Basis & Bounds

| Excluded Lint ID | Standing Baseline | Contract Rule |
| --- | --- | --- |
| `CE-04` | `0` blocking findings | Unbounded tolerance prohibited; cap at explicit baseline (`0`) or record owner ruling with expiry |
| `L-33` | `0` blocking findings | Unbounded tolerance prohibited; cap at explicit baseline (`0`) or record owner ruling with expiry |
| `GATE-HEADLESS` | Removed | Live leg since `ADR-022`; zero tolerance allowed |

## Invariants

- Repo-wide gate tests MUST NOT silently ignore arbitrary counts of blocking findings under content-leg IDs.
- Any temporary tolerance requires a recorded basis, numeric upper bound, and owning ticket ID.
