# Representation Audit

## Purpose and when to use

- Use when the corpus must be checked for form mismatches: facts held in the wrong representation for their class, per the representation forms declared in the class register. The founding specimen is distance held in prose.
- The detecting instrument this audit serves is the form-mismatch lint row in `docs/generation-and-lint.md`, and the drift check in `checklists/drift-checks.md` that carries it.
- Do not use to move the fact yourself: each finding names the owning data file the fact must move to, and the move is a separate act by that file's owner. Do not use for drift of a fact's value (the parity and hygiene scans carry value drift).
- Owner role: Systems.

## Governing rules

- Temporal contract: continuous.
- The class register is the authority for form: a fact's correct representation is the form its class's register row declares. Representation forms are owned in `enums/vocabularies.json`; this skill points at that owner and restates no value from it.
- A finding is live only as a ledger row, never as a fact stated inside a report, per `docs/organization.md`.
- A fact held in prose that its class declares in a typed form is a mismatch on its face, whatever the prose says.

## Inputs

- The class register with declared forms, and the corpus.

## Procedure

- Rotation: the audit walks the corpus class by class over the class register's rows, so every class's declared form is checked against the facts held under it before the audit reads as complete over the set.
- Stopping: work on one class ends when every fact found under it is either in its declared form or carried as a finding naming its owning data file; the audit ends when every class in the register has been walked.

1. **Read the declared forms.** Take each class's declared representation form from the class register.
2. **Walk the corpus.** For each class, examine the facts held under it and compare each fact's actual representation against the declared form.
3. **Record findings.** Write each mismatch as a form-mismatch finding to the ledger, naming the fact, its class, its current representation, and the owning data file the fact must move to.

## Outputs

- Form-mismatch findings to the ledger, each naming the owning data file the fact must move to.

## Verification

- Recompute: walk a sample of classes from the register and confirm every mismatch the recompute finds stands as a ledger finding, and every finding names an owning data file that exists.
- An audit reporting zero mismatches over a corpus a recompute convicts fails verification entire.

## Anti-patterns

- Moving the fact inside the audit instead of filing the finding for its owner.
- Judging form from the fact's appearance instead of the class register's declared form.
- Stating a mismatch in a report's prose with no ledger row behind it.
