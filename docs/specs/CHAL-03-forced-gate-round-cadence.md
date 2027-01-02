# CHAL-03: Forced-Gate Round Cadence & Convening Contract

Owner ticket: `CHAL-03` (`drift`, `unrated` awaiting triage). Status: `implemented_unverified`.
Source: `loop-shape challenge 2027-01-01, F-05`.

## Cadence & Convening Rules

| Parameter | Canonical Home | Value / Rule |
| --- | --- | --- |
| `forced_gate_cadence_rounds` | `loop/config.json` | `6` (every 6 rounds, or immediately on any newly opened incident class) |
| `convening_role` | `meta_audit` | Role responsible for opening the forced-gate round and recording trigger reason |
| `gate_checklist` | `checklists/round-checks.md` | Must verify every new incident class has an assigned owner and blocking check |

## Invariants

- Removing or zeroing `forced_gate_cadence_rounds` requires an ADR ruling; silent omission fails closed during round-check validation.
- Every forced-gate round records `round_id`, `trigger_reason`, `convening_role`, and `incident_classes_reviewed`.
