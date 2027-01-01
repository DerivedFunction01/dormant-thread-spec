# ADR-020: Reconciliation of the parallel founding-gate records

## Basis

- The owner's founding-gate ruling was executed independently on both sides in the same hour: on this side as ADR-019 (commit c196b46), and on the harness side as a parallel record also numbered ADR-019 (commit a1dbdb2, based on 46f7bcd, delivered by bundle and hash-verified on intake). Both records strike the same pause and actuation clauses on the same faces, and both leave the dimension-registers item truthfully unchecked at its recorded state.
- Two decision records carrying one number for one ruling is a defect of form. The landed ADR-019 governs; the parallel file is not landed, and ADR-016 is not edited in place, because a ruling supersedes by a new record rather than by rewriting the record it supersedes.

## Decision

- The parallel record's one substantive clarification is adopted, in its correct scope: final certification of the programme remains the owner's sign-off, as the design record's FOUND-OWNER-SIGNOFF entry names it, and schedule creation, activation, and retirement remain the owner's class. Ticket closures remain the Verifier's act alone, on independent verification; no owner sign-off attaches to a closure.
- The checklist in `checklists/founding-gate.md` stands as the founding record and the readiness tracker for that certification; it binds no round, build, dispatch, or directive, per ADR-019.
- The parallel record's remaining differences (step-title renames, annotation wording, the regenerated schedule-inventory fingerprint of its own config wording) are not landed; the faces as landed under ADR-019 govern.

## Consequences

- Gemini's next sync from origin carries this reconciliation; its parallel ADR-019 file has no counterpart on master and its ADR-016 text stands superseded on the gate clause by ADR-019 as recorded there.
- No ledger state changes under this record.
