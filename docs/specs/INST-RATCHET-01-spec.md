# INST-RATCHET-01: Instance-Extension Ratchet Enforcement Contract

Owner ticket: `INST-RATCHET-01` (`form_mismatch`, `unrated` awaiting triage). Status: `implemented_unverified`.
Source: `blind reconciliation 2027-01-01, F-01`.

## Declared Bounds vs. Standing Baseline

| Metric | Declared Limit | Standing Baseline | Rule |
| --- | --- | --- | --- |
| `orphaned` | `17` | `17` | No net increase; wire `tools/instance_check.py` into gate subprocess checks |
| `overridden` | `8` | `13` | Either enforce hard cap at `8` after curing excess or strike inert CLI flags until `CAND7A42-01` lands |

## Invariants

- Gate CLI flags (`--max-orphaned`, `--max-overridden`) MUST NOT be silently accepted and ignored.
- Every declared ratchet bound must either exit non-zero on breach or be explicitly marked report-only in CLI help and output.
