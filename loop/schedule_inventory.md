# Schedule Inventory

Generated from `loop/config.json` and the current grouped `skills/` tree (ADR-012, pin-free). Pause state is authoritative in this inventory: all Dormant Thread schedules remain **PAUSED** awaiting owner sign-off.

Input fingerprint: e389eab00210bf443a8e7a1923ed98e89f7215dec593e9adbc3a09e5e2df4798

## Role Cadences and Status

- `manager`: cadence `every_1h_at_00`, status `STATUS_PAUSED`, task file `tasks/manager/TASK.md`
- `narrative`: cadence `every_30m_at_15_45`, status `STATUS_PAUSED`, task file `tasks/narrative/TASK.md`
- `systems`: cadence `every_30m_at_05_35`, status `STATUS_PAUSED`, task file `tasks/systems/TASK.md`
- `world_merger`: cadence `every_30m_at_05_35`, status `STATUS_PAUSED`, task file `tasks/world-merger/TASK.md`
- `verifier`: cadence `every_2h_at_25`, status `STATUS_PAUSED`, task file `tasks/verifier/TASK.md`
- `playthrough`: cadence `every_2h_at_02`, status `STATUS_PAUSED`, task file `tasks/playthrough/TASK.md`
- `sim_harness`: cadence `every_2h_at_32`, status `STATUS_PAUSED`, task file `tasks/sim-harness/TASK.md`
- `meta_audit`: cadence `every_2h`, status `STATUS_PAUSED`, task file `tasks/meta-audit/TASK.md`
- `builder_arbitrator`: cadence `every_4h`, status `STATUS_PAUSED`, task file `tasks/builder-arbitrator/TASK.md`
- `extra_builder_1`: cadence `every_1h`, status `STATUS_PAUSED`, task file `tasks/extra-builder-1/TASK.md`
- `extra_builder_2`: cadence `every_1h`, status `STATUS_PAUSED`, task file `tasks/extra-builder-2/TASK.md`
- `extra_builder_3`: cadence `every_1h`, status `STATUS_PAUSED`, task file `tasks/extra-builder-3/TASK.md`
- `extra_builder_4`: cadence `every_1h`, status `STATUS_PAUSED`, task file `tasks/extra-builder-4/TASK.md`
- `extra_builder_5`: cadence `every_1h`, status `STATUS_PAUSED`, task file `tasks/extra-builder-5/TASK.md`
- `extra_builder_6`: cadence `every_1h`, status `STATUS_PAUSED`, task file `tasks/extra-builder-6/TASK.md`
- `extra_builder_7`: cadence `every_1h`, status `STATUS_PAUSED`, task file `tasks/extra-builder-7/TASK.md`
- `extra_builder_8`: cadence `every_1h`, status `STATUS_PAUSED`, task file `tasks/extra-builder-8/TASK.md`

## Dispatch Precedence and Bounds

- Precedence order: governed by `loop/config.json` (`dispatch.precedence`; not restated here per L-23)

- Anti-starvation bound: 4
- Governance reserved capacity: 1
- Operating cost measure: `wakes_per_hour_and_tokens_per_round`
- Analysis corpus count: 19 files

## Balance (review-and-generation budget)

Layer declarations and the budget stand in `loop/config.json` (the roles' `layer` fields and the `balance` block); the figures below recompute from the cadence and layer declarations above.

- `manager`: layer review/coordination, 1 wake per hour
- `verifier`: layer review/coordination, 0.5 wakes per hour
- `meta_audit`: layer review/coordination, 0.5 wakes per hour
- `builder_arbitrator`: layer review/coordination, 0.25 wakes per hour
- `narrative`: layer generation/execution, 2 wakes per hour
- `systems`: layer generation/execution, 2 wakes per hour
- `world_merger`: layer generation/execution, 2 wakes per hour
- `playthrough`: layer generation/execution, 0.5 wakes per hour; span: storyline graph and all slices per wake
- `sim_harness`: layer generation/execution, 0.5 wakes per hour
- `extra_builder_1`: layer generation/execution, 1 wake per hour
- `extra_builder_2`: layer generation/execution, 1 wake per hour
- `extra_builder_3`: layer generation/execution, 1 wake per hour
- `extra_builder_4`: layer generation/execution, 1 wake per hour
- `extra_builder_5`: layer generation/execution, 1 wake per hour
- `extra_builder_6`: layer generation/execution, 1 wake per hour
- `extra_builder_7`: layer generation/execution, 1 wake per hour
- `extra_builder_8`: layer generation/execution, 1 wake per hour
- Total declared wakes: 17.25 per hour; review-layer wakes: 2.25 per hour; review share 13.0 percent, at or under the declared cap of 20 percent
- Exception/sampling lane for the review stream: `verifier` (declared in the loop config balance block)

## Active Grouped Skill Paths (ADR-012)

- `skills/combination_pricing`
- `skills/completeness_audit`
- `skills/design/deterministic_scenario_walkthrough`
- `skills/design/narrative_architecture`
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
