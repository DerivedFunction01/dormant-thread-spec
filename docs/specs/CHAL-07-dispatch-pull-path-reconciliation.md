# CHAL-07: Dispatch Register Pull-Path Reconciliation

Owner ticket: `CHAL-07` (`form_mismatch`, `unrated` awaiting triage). Status: `implemented_unverified`.
Source: `loop-shape challenge 2027-01-01, F-08`.

## Reconciled Ownership & Pull Path

| Surface | Superseded Claim | Canonical Working Path |
| --- | --- | --- |
| Dispatch queue read | Unimplemented board tool | `python3 ledger/ledger.py ready` (live read path) |
| State transition writer | Unimplemented board tool | `python3 ledger/ledger.py transition` (single-writer mutation path) |
| Manifest status | Undeclared board tool input | Board tool remains marked non-implemented in `tools/manifest.json` until formally delivered |

## Invariants

- Dispatch register contracts MUST cite `ledger/ledger.py ready` and `ledger/ledger.py transition` as the sole live dispatch interface.
- No contract may treat an unimplemented board tool as an active dependency.
