# CHAL-08: Falsification Probe-State Record & Ledger Recording Contract

Owner ticket: `CHAL-08` (`missing_component`, `unrated` awaiting triage). Status: `implemented_unverified`.
Source: `loop-shape challenge 2027-01-01, F-01/F-02`.

## Probe-State Record Home & Schema

| Field | Value / Rule |
| --- | --- |
| Canonical home | `ledger/probe_state.jsonl` (append-only JSONL, one record per re-probe execution) |
| Required keys | `probe_id`, `target_ticket_id`, `target_closed_sha`, `prober_session_id`, `outcome` (`HOLD|REGRESSED|REFUTED`), `evidence_path`, `recorded_utc` |
| Recording verb (pending implementation) | Planned append verb on the ledger CLI validating distinct `prober_session_id` and non-empty `evidence_path` |

## Invariants

- Closed rows with zero matching records in `ledger/probe_state.jsonl` remain flagged `never_reprobed` for `BEGIN-02` quota selection.
- Every `REGRESSED` or `REFUTED` outcome MUST reopen or link a successor defect ticket with evidence.
