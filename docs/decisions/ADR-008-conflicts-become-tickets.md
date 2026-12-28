# ADR-008: Conflicts become tickets in the ledger

## Decision

A conflict between a predecessor form and this repo's governing form is carried as a ticket in `ledger/defects.jsonl`, the repo's single ticket and defect register, never as a parked unsettled defect and never as two preserved parallel forms. The ticket states the conflict, both forms, and the cure: one policy landed through the contract change form, updating the governing document and its ownership surface in the same act that closes the ticket.

While a conflict ticket stands open, the repo's governing form governs the tree. The predecessor form is not preserved as a parallel policy, and no work waits on the ticket.

The ledger tool carries a transition verb (`ledger.py transition --id <row> [--state <state>] [--title <title>]`) so a row's state and charge change through the register's sole writer; the register is never edited by hand.

## Basis

Owner direction: conflicts become tickets, cured properly through the repo's own machinery; the register and its tool were built for this and are the surface the repo's other worker reads. External issue and pull request surfaces are not part of this repo's working form.

## Consequences

Ledger row GOV-A10 is converted by this act from a parked ruling conflict (neither form adopted) to an open ticket under this rule: the archive policy conflict is cured by landing one archive policy, and the repo form governs in the interim. Any later conflict found by any pass enters as a ticket in the same form rather than as a defect awaiting a ruling.
