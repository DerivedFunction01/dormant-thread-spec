# Schedule Inventory

Generated from `loop/config.json` and the current grouped `skills/` tree (ADR-012, pin-free). Schedule status is not repo content and stands in no inventory: its single home is the harness's own task surface.

Input fingerprint: 1d697de2c8690ae195ea13a372e80f1a9f9be8d0034357b4e9c5329f0a9e3a58

## Role Cadences

- `manager`: cadence `every_1h_at_00`, task file `tasks/manager/TASK.md`
- `narrative`: cadence `every_30m_at_15_45`, task file `tasks/narrative/TASK.md`
- `systems`: cadence `every_30m_at_05_35`, task file `tasks/systems/TASK.md`
- `world_merger`: cadence `every_30m_at_05_35`, task file `tasks/world-merger/TASK.md`
- `verifier`: cadence `every_2h_at_25`, task file `tasks/verifier/TASK.md`
- `playthrough`: cadence `every_2h_at_02`, task file `tasks/playthrough/TASK.md`
- `sim_harness`: cadence `every_2h_at_32`, task file `tasks/sim-harness/TASK.md`
- `meta_audit`: cadence stands on the harness's schedule surface (not repo content; ADR-016), task file `tasks/meta-audit/TASK.md`
- `builder_arbitrator`: cadence stands on the harness's schedule surface (not repo content; ADR-016), task file `tasks/builder-arbitrator/TASK.md`
- `extra_builder`: cadence stands on the harness's schedule surface (not repo content; ADR-016), instances: 8 (floor 3, cap 14), task file `tasks/extra-builder/TASK.md`

## Dispatch Precedence and Bounds

- Precedence order: governed by `loop/config.json` (`dispatch.precedence`; not restated here per L-23)

- Anti-starvation bound: 4
- Governance reserved capacity: 1
- Operating cost measure: `wakes_per_hour_and_tokens_per_round`
- Analysis corpus count: 19 files

## Balance (review-and-generation budget)

Layer declarations and the budget stand in `loop/config.json` (the roles' `layer` fields and the `balance` block); the figures below recompute from the cadence and layer declarations above. Roles whose cadence stands on the harness's schedule surface declare no cadence in the config; their wakes stand outside these figures.

- `manager`: layer review/coordination, 1 wake per hour
- `verifier`: layer review/coordination, 0.5 wakes per hour
- `meta_audit`: layer review/coordination, cadence on the harness's schedule surface (wakes outside these figures)
- `builder_arbitrator`: layer review/coordination, cadence on the harness's schedule surface (wakes outside these figures)
- `narrative`: layer generation/execution, 2 wakes per hour
- `systems`: layer generation/execution, 2 wakes per hour
- `world_merger`: layer generation/execution, 2 wakes per hour
- `playthrough`: layer generation/execution, 0.5 wakes per hour; span: storyline graph and all slices per wake
- `sim_harness`: layer generation/execution, 0.5 wakes per hour
- `extra_builder`: layer generation/execution, cadence on the harness's schedule surface (wakes outside these figures)
- Total declared wakes: 8.5 per hour; review-layer wakes: 1.5 per hour; review share 17.6 percent, at or under the declared cap of 20 percent
- Exception/sampling lane for the review stream: `verifier` (declared in the loop config balance block)

## Active Grouped Skill Paths (ADR-012)

- `skills/combination_pricing`
- `skills/completeness_audit`
- `skills/design/deterministic_scenario_walkthrough`
- `skills/design/narrative_architecture`
- `skills/design/progression_design`
- `skills/design/structural_reference_extraction`
- `skills/design/systemic_balance_and_limits`
- `skills/dimension_challenge`
- `skills/representation_audit`
- `skills/research/meta_analysis`
- `skills/review/adversarial_challenger`
- `skills/review/autonomous_improvement_loop`
- `skills/review/component_gap_detection`
- `skills/review/correction_loop`
- `skills/review/creative_narrative_critic`
- `skills/review/instance_extension`
- `skills/review/loop_design`
- `skills/review/pillar_breadth_audit`
- `skills/review/spec_governance_and_hygiene`
- `skills/revisit_derivation`
- `skills/seed_draw`
