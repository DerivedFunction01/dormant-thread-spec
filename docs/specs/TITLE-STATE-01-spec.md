# TITLE-STATE-01: Ledger Title-State Coherence Contract

Owner ticket: `TITLE-STATE-01` (`semantic_drift`, `unrated` awaiting triage). Status: `implemented_unverified`.
Source: `blind reconciliation 2027-01-01, F-06`.

## Coherence Rules

| Rule | Check | Failure Action |
| --- | --- | --- |
| Closed-row title hygiene | Rows with `state == "closed"` MUST NOT carry trailing live-state suffixes such as `(implemented_unverified; awaiting independent verifier closure)` | Emit semantic-drift finding for verifier title cure |
| Standing population | 21 closed rows identified at `9e5aaab` (`INTAKE-09-*`, `INTAKE-12-*`, `INTAKE-15-*`, `INTAKE-16-*`, `INTAKE-ADVSYS-*`, `GOV-B20`, `GOV-B28`) | Strip stale suffix on verifier pass; never flip state |

## Invariants

- The `state` field in `ledger/defects.jsonl` is the sole authority for row lifecycle state; titles MUST remain state-neutral or match `state`.
- Automated title-state checks complement field-only checks (`L-36`) to prevent recurrence.
