# ADR-005: Contract scaffold layout delta from the plan's staged layout

## Decision

The contract scaffold's layout governs: contract surfaces live at the root (`checklists/`, `enums/`, `roles/`, `skills/`), lane prose lives under `docs/lanes/`, the sim lives under `sim/`, and SPEC.md is an index whose tallies are generated. This supersedes the staged layout sketched in the conversion plan's section 3, which placed lanes at the root, code under a package directory, and prose in Diataxis subdirectories.

## Basis

The plan's layout was drawn for the full repo including migrated code; the contract portion separates contract surfaces from content and code so each has one owner and one review route. The delta is recorded here rather than left as a silent divergence between the plan and the scaffold, which is the divergence-by-copy failure in miniature.

## Consequences

When the remaining portions are built, they land in this layout or under a superseding ADR. The plan's section 3 layout is read through this ADR.
