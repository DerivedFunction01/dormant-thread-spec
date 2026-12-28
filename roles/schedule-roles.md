# Schedule roles

The roles place: one home per repo for the loop's roles. Each role is stated as pointers only, to its skills, its checklist sections, and its loop form; this file restates nothing those surfaces carry. Cadences are configuration: each role declares its cadence in `loop/config.json` under its loop-form key, and no cadence value appears here. Producer and verifier are distinct identities and never the same seat in a round.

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
- Loop form: `roles.manager` in loop config; dispatch precedence in `docs/lifecycle.md`

### Systems
- Skills: `skills/revisit_derivation/`, `skills/representation_audit/`, `skills/spec_governance_and_hygiene/`
- Checklists: `checklists/drift-checks.md`, `checklists/json-exhaustiveness.md`
- Loop form: `roles.systems` in loop config; canonical-form rules in `docs/canonical-form.md`

### World-Merger
- Skills: `skills/dimension_challenge/` (register owner), `skills/combination_pricing/` (bridge and divergence work)
- Checklists: `checklists/dimension-challenge.md`
- Loop form: `roles.world_merger` in loop config

### Narrative
- Skills: `skills/seed_draw/` (extraction side), `skills/dimension_challenge/` (candidate axes)
- Checklists: `checklists/augmentation-depth.md`, `checklists/dimension-challenge.md`
- Loop form: `roles.narrative` in loop config; work modes per class in `assets/classes.json`

### Verifier
- Skills: `skills/completeness_audit/`, `skills/adversarial_challenger/`, `skills/meta_analysis/`
- Checklists: `checklists/completeness-map.md`, `checklists/round-checks.md` (verification items)
- Loop form: `roles.verifier` in loop config; evidence bounded by the corpus pin block in `docs/loop-definition.md`

### Playthrough
- Skills: none of its own; it walks under the Verifier's independence rule
- Checklists: `checklists/round-checks.md` (playthrough items)
- Loop form: `roles.playthrough` in loop config; graph checks in `graph/validate_graph.py`

### Sim-Harness
- Skills: `skills/correction_loop/` (regression discipline)
- Checklists: `checklists/founding-gate.md` (rehearsal items), `checklists/round-checks.md` (harness items)
- Loop form: `roles.sim_harness` in loop config; regression set at `docs/instances/regression_cases.json`
