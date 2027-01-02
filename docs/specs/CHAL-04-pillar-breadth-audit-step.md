# CHAL-04: Pillar Breadth Audit Explicit Step Contract

Owner ticket: `CHAL-04` (`missing_component`, `unrated` awaiting triage). Status: `implemented_unverified`.

## Producer & Consumer Binding

| Field | Value / Rule |
| --- | --- |
| Owning step role | `meta_audit` (runs once per audit cycle before downstream synthesis) |
| Required output artifact | `pillar_breadth_audit` coverage matrix with per-pillar status and open gaps |
| Consumer guard | The four consumer roles MUST read the latest dated matrix artifact and fail closed if missing or stale |

## Invariants

- Every pillar listed in the breadth matrix carries an explicit `COVERED|PARTIAL|MISSING` state and evidence pointer.
- Downstream roles may not treat an omitted pillar breadth audit as passed.
