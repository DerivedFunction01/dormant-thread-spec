# Schedule roles

The roles place: one home per repo for the loop's roles. Each role is stated as pointers only, to its skills, its checklist sections, and its task folder; this file restates nothing those surfaces carry. Cadence intent has one home, the role's task file at `tasks/<folder>/TASK.md`; spacing for a cadence lives only in the binding's schedule configuration at `bindings/gemini/schedule-config.json`, and no cadence value appears here. Producer and verifier are distinct identities and never the same seat in a round. Producers mark their work implemented-unverified only; closing as verified belongs solely to the Verifier. A mechanical board-sync fallback runs inside the Verifier task only when the board lags already-landed verification reports and the Manager's shell is unavailable, and it performs board sync only, never verification.

## Order

```mermaid
flowchart TD
    A[Manager] --> B[Systems]
    B --> C[World-Merger]
    C --> D[Narrative]
    D --> E[Verifier]
    E -->|findings| F[Ledger]
    E -->|clean| G[Round closes]
    F --> A
    G --> A
    H[Playthrough] -.->|findings| F
    I[Sim-Harness] -.->|findings| F
```

Playthrough and Sim-Harness run on their own declared cadences and report into the ledger; they do not gate the per-round order above. What each role does inside its step is defined by its skills and checklists below, not by this chart.

## Roles

### Manager
- Skills: `skills/seed_draw/`, `skills/combination_pricing/` (pricing owner), `skills/autonomous_improvement_loop/`
- Checklists: `checklists/round-checks.md` (round open, dispatch, round close), `checklists/founding-gate.md` (pin verification)
- Task: `tasks/manager/`; loop form: the task folder `tasks/manager/` is the loop form's home (loop config key `roles.manager` points at it); dispatch precedence in `docs/lifecycle.md`

### Systems
- Skills: `skills/revisit_derivation/`, `skills/representation_audit/`, `skills/spec_governance_and_hygiene/`
- Checklists: `checklists/drift-checks.md`, `checklists/json-exhaustiveness.md`
- Task: `tasks/systems/`; loop form: the task folder `tasks/systems/` is the loop form's home (loop config key `roles.systems` points at it); canonical-form rules in `docs/canonical-form.md`

### World-Merger
- Skills: `skills/dimension_challenge/` (register owner), `skills/combination_pricing/` (bridge and divergence work)
- Checklists: `checklists/dimension-challenge.md`
- Task: `tasks/world-merger/`; loop form: the task folder `tasks/world-merger/` is the loop form's home (loop config key `roles.world_merger` points at it)

### Narrative
- Skills: `skills/seed_draw/` (extraction side), `skills/dimension_challenge/` (candidate axes)
- Checklists: `checklists/augmentation-depth.md`, `checklists/dimension-challenge.md`
- Task: `tasks/narrative/`; loop form: the task folder `tasks/narrative/` is the loop form's home (loop config key `roles.narrative` points at it); work modes per class in `assets/classes.json`

### Verifier
- Skills: `skills/completeness_audit/`, `skills/adversarial_challenger/`, `skills/meta_analysis/`
- Checklists: `checklists/completeness-map.md`, `checklists/round-checks.md` (verification items)
- Task: `tasks/verifier/`; loop form: the task folder `tasks/verifier/` is the loop form's home (loop config key `roles.verifier` points at it); evidence bounded by the corpus pin block in `docs/loop-definition.md`

### Playthrough
- Skills: none of its own; it walks under the Verifier's independence rule
- Checklists: `checklists/round-checks.md` (playthrough items)
- Task: `tasks/playthrough/`; loop form: the task folder `tasks/playthrough/` is the loop form's home (loop config key `roles.playthrough` points at it); graph checks in `graph/validate_graph.py`

### Sim-Harness
- Skills: `skills/correction_loop/` (regression discipline)
- Checklists: `checklists/founding-gate.md` (rehearsal items), `checklists/round-checks.md` (harness items)
- Task: `tasks/sim-harness/`; loop form: the task folder `tasks/sim-harness/` is the loop form's home (loop config key `roles.sim_harness` points at it); regression set at `docs/instances/regression_cases.json`
