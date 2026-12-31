# AGENTS.md

## The single-owner rule

Every fact, constant, enum, and content class has exactly one writable owner in this tree, named in `docs/organization.md` and in the owning directory's `OWNERSHIP.md`. Any other surface that shows the value is generated from the owner by a named tool and carries a generation stamp. A hand edit to a generated surface is a defect. A second writable copy of an owned value is a defect, whether or not the copies currently agree.

## The reference rule

Prose never restates a canonical value. A document that needs a value owned elsewhere references it by path and field sentinel, in the form `[[ref:<path>#<field>]]`. Coverage stands in two classes, as `docs/canonical-form.md` rule (b) states them: sentinel resolution is mechanical only over catalogued skill cores, through the instance checker; over registers, enumerations, and data files the reference discipline is judgment-covered, carried by the parity and hygiene scans, whose flags (unresolvable sentinels, restated canonical literals, superseded-term pairs scoped to their entity outside the owning file) stand as findings on a reader's recompute. No surface in this repo claims resolver coverage past those classes.

## The ruling rule

A ruling or correction lands only as the canonical file change plus its ADR in `docs/decisions/`, in the same act. A steering document by itself changes nothing. Downstream faces still carrying a superseded value after its ADR lands are gate defects.

## Generated surfaces

`SPEC.md` tallies, `ledger/STATUS.md`, all of `exports/` (board faces and the map included), the repo graph, CODEOWNERS, and the schedule inventory are generated. Their generators are named in `docs/generation-and-lint.md`. Generated files carry the configuration fingerprint of the state they were generated from; a fingerprint mismatch is stale by reading.

## Task execution form

Before running a script or invoking a shell for a task, the governing execution rules for that task are read in full. Task work runs through standalone script files, one command per invocation, never inline compound commands.

## Addenda are banned as a form

A correction edits its owning file. History is git's. No file accumulates dated addenda, correction logs, or superseded copies of itself inside the tree; superseded material leaves the tree or enters `archive/` under its single governing policy (`docs/decisions/ADR-018-archive-policy.md`, `archive/OWNERSHIP.md`).
