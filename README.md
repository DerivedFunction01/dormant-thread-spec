# Repo contract scaffold (name to be set)

This tree is the contract portion of the conversion plan at `~/workspace/gemini-dormant-repo-plan/PLAN-DRAFT.md`: spec, docs, directory organization, checklists, enumerations, the skills register, and schedule roles. Content migration, code decomposition, ledger and graph conversion, and loop execution are out of this scaffold's scope and are handled separately.

The repo name and location are not yet ruled. This scaffold is built to be lifted whole into the named repo; nothing in it depends on the name.

## What is here

- `SPEC.md`: index only; points at the owning docs.
- `AGENTS.md`: the single-owner rule and the generated-surface rule, stated once.
- `docs/`: the contract documents: organization, canonical form, content lifecycle, expansion, loop definition, schema evolution, generation and lint, and the founding ADRs.
- `checklists/`: the founding gate, the checklist completeness map, the dimension-challenge checklist, the augmentation depth checklist, the drift checks, the round checks, and the JSON exhaustiveness checklist.
- `enums/vocabularies.json`: every closed vocabulary the contract uses, in one owned file.
- `data/schemas/`: the shape contracts for the canonical registers (seed register, dimension register, class register, coverage grid, protagonist, spatial data).
- `skills/SKILLS-REGISTER.md`: the skills to be added, each with purpose, inputs, outputs, and owner.
- `roles/schedule-roles.md`: the schedule roles, their responsibilities, and the order chart (cadence is configuration, not contract).
- `loop/config.example.json`: the loop config shape: pin fields, role cadences as declared fields, lifecycle machinery switches. Values are set at founding, not here.
- Empty owned directories (`assets/`, `graph/`, `ledger/`, `sim/`, `data/`, `tools/`, `tests/`, `exports/`, `archive/`) carry an `OWNERSHIP.md` each, stating what the directory owns and what may never be written there by hand.
- `GEMINI-RESUME.md` and `gemini/tasks-descriptions.json`: the Gemini-side resume handoff, with the corrected task descriptions for the schedule roles declared in `roles/schedule-roles.md`, ready to apply to the Drive tasks payload when the owner reactivates the loop.
