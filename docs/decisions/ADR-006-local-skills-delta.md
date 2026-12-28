# ADR-006: Local delta, repo contract skills

## Decision

The skills in `skills/SKILLS-REGISTER.md` (dimension-challenge, seed-draw, combination-pricing, revisit-derivation, representation-audit, completeness-audit) are authored as repo-local skills under the owner's contract commission of 2026-12-27. This is a recorded local delta against the conversion plan's adoption note that the loop imports its instruments at the pin and proposes no new skill.

## Basis

The plan's note governs the loop's adopted machinery (dispatcher, ledger, and the starter's loop instruments), which this scaffold does not re-propose. The registered skills are contract instruments for mechanisms the plan itself created for this repo (dimension challenge, seed draw, combination pricing, revisit derivation, representation audit, completeness audit) that no pinned skill carries. The owner commissioned the skills register explicitly as part of the contract portion.

## Consequences

The skills are specified in the register, implemented against it, and vendored at the pin like any other skill the loop reads. If a pinned starter skill later covers one of them, the local skill retires under the instance-extension discipline rather than competing with it.
