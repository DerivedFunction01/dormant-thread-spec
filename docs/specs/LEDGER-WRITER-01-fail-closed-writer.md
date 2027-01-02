# LEDGER-WRITER-01: Fail-Closed Ledger Writer (`transition_row` & `append_row`)

Owner ticket: `LEDGER-WRITER-01` (`defect`, `unrated` awaiting triage). Status: `implemented_unverified`.
Target module: `ledger/ledger.py`. Data store: `ledger/defects.jsonl`.

## Required Fail-Closed Guards

| Function | Current Risk | Required Cure |
| --- | --- | --- |
| `transition_row` | Skips CE validation silently if enforcement module or enums file fails to load | Fail closed with non-zero exit and explicit diagnostic when either dependency is missing or unreadable |
| `append_row` | Performs no schema validation, no enum check, and no duplicate-ID check | Validate required fields, enum membership, and reject duplicate `id` values before writing |
| Duplicate remediation | Duplicate IDs (such as `CAND7A42-01`) break single-row transitions | Add deterministic duplicate-ID audit check and require explicit unique IDs for all new appends |

## Invariants

- No verifier closure or state transition may bypass CE validation due to missing helper modules or enum files.
- Appends MUST be atomic and validated in memory prior to mutating `ledger/defects.jsonl`.
