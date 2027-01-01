# Skills register

This register records the skills physically present under `skills/`, the skill root, each in `skills/<name>/` form carrying its `SKILL.md` and `skill.yaml` and any companion files its entry names.

## Imported from the starter

Starter-owned skills, present as copies that arrived by the starter's sync into the homes this register records. They are read-only in this repo: their owner is the starter, a change lands there, and the changed copy arrives by sync. This register records what is present and where; it carries no version stamp for them.

- `autonomous_improvement_loop`: `skills/review/autonomous_improvement_loop/`
- `loop_design`: `skills/review/loop_design/`
- `adversarial_challenger`: `skills/review/adversarial_challenger/`
- `meta_analysis`: `skills/research/meta_analysis/`
- `instance_extension`: `skills/review/instance_extension/`
- `spec_governance_and_hygiene`: `skills/review/spec_governance_and_hygiene/`
- `correction_loop`: `skills/review/correction_loop/`
- `component_gap_detection`: `skills/review/component_gap_detection/`
- `pillar_breadth_audit`: `skills/review/pillar_breadth_audit/`
- `progression_design`: `skills/design/progression_design/`
- `structural_reference_extraction`: `skills/design/structural_reference_extraction/`
- `deterministic_scenario_walkthrough`: `skills/design/deterministic_scenario_walkthrough/`
- `systemic_balance_and_limits`: `skills/design/systemic_balance_and_limits/`

The imported entries above are not re-specified in this register; their own `SKILL.md` files are their specs. `component_gap_detection` and `pillar_breadth_audit` are present because the imported skills route loop work to them: the improvement loop's gap specification routes uncovered classes and whole-domain pillar coverage to them, and meta-analysis invokes the gap detection pass where a standing self-claim asserts completeness. `progression_design` and `structural_reference_extraction` are present on the same ground: the carried design skills route progression gating, verb-teaching arcs, and transferable-mechanism extraction to them, and the review skills route depth studies and single-source extraction to `structural_reference_extraction`. `deterministic_scenario_walkthrough` and `systemic_balance_and_limits` are present on the same ground: the playthrough body routes scenario traversal to the walkthrough and balance work to the limits skill, and the schedule inventory records both.

## Authored local skills

Skills the repo's loop needs that the starter's skill set does not already carry. Each entry below is a spec: purpose, inputs, outputs, owner role. Each implementation is authored against this register and lives at the path its entry names. That these entries are new local skills at all is a recorded local delta: ADR-006.

## dimension-challenge

- Physical location: `skills/dimension_challenge/` (`SKILL.md`, `skill.yaml`).
- Purpose: run the dimension-challenge pass on a content class (checklist: `checklists/dimension-challenge.md`).
- Inputs: the class's dimension register, its instances, its seed rows, sibling class registers.
- Outputs: an updated register with per-candidate outcomes and reasons, and the challenge stamp.
- Owner role: World-Merger (register), with Narrative proposing candidate axes.

## seed-draw

- Physical location: `skills/seed_draw/` (`SKILL.md`, `skill.yaml`).
- Purpose: decide and record seed draws under the draw policy (`docs/expansion.md`).
- Inputs: coverage grid state, seed register remainders, drawn-but-unextracted count, class state.
- Outputs: a draw event with a `draw_reason`, or a refusal with a `no_draw_reason`, recorded in the seed register.
- Owner role: Manager.

## combination-pricing

- Physical location: `skills/combination_pricing/` (`SKILL.md`, `skill.yaml`).
- Purpose: price a candidate bundle against the corpus: coverage gain, whole-graph connectivity delta, bridge value, divergence differentiation.
- Inputs: candidate bundle, graph before state, coverage grids, dimension registers.
- Outputs: a priced bundle record, owned in the round ledger alongside the dispatch it prices, that the Manager dispatches from and the Verifier scores against. Every figure in the record is marked computed or judgment-class (bridge value judgment-class always, behind a named judge and falsification quota), no single scalar stands as the bundle's price, and the figures are ledger fields fixed at pricing time under the figure discipline in `docs/expansion.md`.
- Owner role: Manager (pricing), Verifier (scoring).

## revisit-derivation

- Physical location: `skills/revisit_derivation/` (`SKILL.md`, `skill.yaml`).
- Purpose: derive the revisit queue from canonical changes: every referencing file of a changed fact receives a revisit row; staleness cadences add their rows.
- Inputs: sentinel reference graph, canonical change set, loop config cadences.
- Outputs: revisit rows in the ledger, each with its triggering change.
- Owner role: Systems.

## representation-audit

- Physical location: `skills/representation_audit/` (`SKILL.md`, `skill.yaml`).
- Purpose: find form mismatches: facts held in the wrong representation for their class (distance in prose is the founding specimen), per the representation forms declared in the class register.
- Inputs: class register with declared forms, the corpus.
- Outputs: form-mismatch findings to the ledger, each naming the owning data file the fact must move to.
- Owner role: Systems.

## completeness-audit

- Physical location: `skills/completeness_audit/` (`SKILL.md`, `skill.yaml`).
- Purpose: verify the checklist completeness map against reality: every mapped detector exists, every failure class has one, judgment-class rows carry a named judge and quota.
- Inputs: `checklists/completeness-map.md`, the checklists and gate checks it names, and the failure and drift rows recorded in the ledger.
- Outputs: one verdict per completeness-map row, recorded as founding-gate checklist evidence; unmapped classes recorded as blocking any completeness claim over the set, never as blocking the work itself.
- Owner role: Verifier.

## Narrative & creative architecture skills (role-bound, INTAKE-12-11)

Role-bound design and review skills already present under `skills/design/` and `skills/review/`, explicitly wired here so producer and verifier roles load them consistently during narrative work:

### narrative_architecture

- Physical location: `skills/design/narrative_architecture/` (`SKILL.md`, `skill.yaml`).
- Purpose: structural spine, causal beat chains, clue-redundancy graphs, two-layer split (`spec` vs `bible_and_sample_scenes`), storylet headers, voice differentiation, and exclusive ending predicates.
- Role binding: **Mandatory load for `narrative` / `builder_narrative_lanes` producers** before authoring or revising `LANE-E`, `LANE-I`, `LANE-K`, or `LANE-L` story/world/dialogue content; co-loaded by **`verifier`** during creative audits.

### creative_narrative_critic

- Physical location: `skills/review/creative_narrative_critic/` (`SKILL.md`, `checklist.md`, `skill.yaml`).
- Purpose: independent clean-context creative grading form auditing every rule declared in `narrative_architecture`.
- Role binding: **Mandatory load for `verifier`** on independent review of narrative, dialogue, lore, and ending tickets (producer != verifier separation).
