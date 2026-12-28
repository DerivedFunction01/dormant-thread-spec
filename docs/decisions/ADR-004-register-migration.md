# ADR-004: The register migrates from the challenge log to the ledger

## Decision

The single ticket and defect register is `ledger/defects.jsonl`, read and written only by the ledger tool. The predecessor corpus's challenge and correction log enters `archive/` as a read-only evidence record, and its live items enter the ledger as rows in the migration act. No register face exists outside the ledger and its generated views.

## Basis

The predecessor corpus carried its register as prose logs whose tallies no surface could compute (the flag and ticket counts diverged across at least four incompatible totals). A register that cannot be computed cannot be checked, and an uncheckable register drifts by construction.

## Consequences

Tallies are computed by the ledger tool only (completeness map D2, F7). The archived log is evidence under the archive rule and is never edited or cited as current state.
