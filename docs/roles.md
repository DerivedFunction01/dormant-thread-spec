# Roles

The roles place: one home for the loop's roles. Each role stands as one section, stated as pointers and restating nothing the pointed-at surfaces carry: the charge in one line, the skills it runs by their catalog names, the checklist sections it executes by file and section, and its loop form as pointers. Cadence intent stands in the role's task file at `tasks/<folder>/TASK.md`, never here; spacing lives only in the binding's schedule configuration at `bindings/gemini/schedule-config.json`. The order the roles turn in stands in the loop-flow place, `docs/loop-flow.md`, which governs the sequence. Producer and verifier are distinct identities and never the same seat in a round; that rule's home is the loop design record (`loop/design_record.md`).

## Manager

Charge: Manage Dormant Thread dispatch board.

- Skills: `skills/seed_draw/`, `skills/combination_pricing/` (pricing owner), `skills/review/autonomous_improvement_loop/`
- Checklists: `checklists/round-checks.md` (round open, dispatch, round close), `checklists/founding-gate.md`
- Task: `tasks/manager/`; loop form: the task folder `tasks/manager/` is the loop form's home (loop config key `roles.manager` points at it); dispatch precedence in `docs/lifecycle.md`

## Systems

Charge: Execute Dormant Thread systems tickets.

- Skills: `skills/revisit_derivation/`, `skills/representation_audit/`, `skills/review/spec_governance_and_hygiene/`
- Checklists: `checklists/drift-checks.md`, `checklists/json-exhaustiveness.md`
- Task: `tasks/systems/`; loop form: the task folder `tasks/systems/` is the loop form's home (loop config key `roles.systems` points at it); canonical-form rules in `docs/canonical-form.md`

## World-Merger

Charge: Merge addenda and world tickets.

- Skills: `skills/dimension_challenge/` (register owner), `skills/combination_pricing/` (bridge and divergence work)
- Checklists: `checklists/dimension-challenge.md`
- Task: `tasks/world-merger/`; loop form: the task folder `tasks/world-merger/` is the loop form's home (loop config key `roles.world_merger` points at it)

## Narrative

Charge: Execute Dormant Thread narrative tickets.

- Skills: `skills/seed_draw/` (extraction side), `skills/dimension_challenge/` (candidate axes)
- Checklists: `checklists/augmentation-depth.md`, `checklists/dimension-challenge.md`
- Task: `tasks/narrative/`; loop form: the task folder `tasks/narrative/` is the loop form's home (loop config key `roles.narrative` points at it); work modes per class in `assets/classes.json`

## Verifier

Charge: Verify Dormant Thread tickets independently.

- Skills: `skills/completeness_audit/`, `skills/review/adversarial_challenger/`, `skills/research/meta_analysis/`
- Checklists: `checklists/completeness-map.md`, `checklists/round-checks.md` (verification items)
- Task: `tasks/verifier/`; loop form: the task folder `tasks/verifier/` is the loop form's home (loop config key `roles.verifier` points at it); evidence bounded by the corpus pin block in `docs/loop-definition.md`

## Playthrough

Charge: Run Dormant Thread simulated playthrough.

- Skills: none of its own; it walks under the Verifier's independence rule
- Checklists: `checklists/round-checks.md` (playthrough items)
- Task: `tasks/playthrough/`; loop form: the task folder `tasks/playthrough/` is the loop form's home (loop config key `roles.playthrough` points at it); graph checks in `graph/validate_graph.py`

## Sim-Harness

Charge: Evolve Dormant Thread sim harness.

- Skills: `skills/review/correction_loop/` (regression discipline)
- Checklists: `checklists/founding-gate.md` (rehearsal items), `checklists/round-checks.md` (harness items)
- Task: `tasks/sim-harness/`; loop form: the task folder `tasks/sim-harness/` is the loop form's home (loop config key `roles.sim_harness` points at it); regression set at `docs/instances/regression_cases.json`

## Meta-Audit

Charge: Steer Dormant Thread dispatch against starvation and aged blockers.

- Skills: `skills/research/meta_analysis/`, `skills/review/pillar_breadth_audit/`, `skills/review/component_gap_detection/`, `skills/completeness_audit/`
- Checklists: `checklists/founding-gate.md`
- Task: `tasks/meta-audit/`; loop form: the task folder `tasks/meta-audit/` is the loop form's home (loop config key `roles.meta_audit` points at it); steering leaves the role as directives in the ledger for the Manager's intake, and closure stands with the Verifier alone

## Builder-Arbitrator

Charge: Scale and assign the Dormant Thread extra builder pool.

- Skills: `skills/review/autonomous_improvement_loop/`, `skills/combination_pricing/`
- Checklists: `checklists/founding-gate.md`
- Task: `tasks/builder-arbitrator/`; loop form: the task folder `tasks/builder-arbitrator/` is the loop form's home (loop config key `roles.builder_arbitrator` points at it); pool bounds in the role's entry in `loop/config.json`

## Extra Builders

Charge: Execute Dormant Thread overflow tickets, one focused ticket per builder instance per tick.

- Skills: the pulled ticket's owning lane form (its task body and the skills it cites)
- Checklists: `checklists/founding-gate.md`
- Task: `tasks/extra-builder/`; loop form: one task folder for the single Extra Builder role (loop config key `roles.extra_builder` points at it); the instance count is a sizing parameter in that config entry, bounded by the Builder-Arbitrator's declared bounds; assignments stand in the Builder-Arbitrator's ledger records
