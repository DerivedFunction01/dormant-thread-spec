# Schedule Inventory

Generated from `loop/config.json` and the current grouped `skills/` tree (ADR-012, pin-free). Pause state is authoritative in this inventory: all 7 Dormant Thread schedules remain **PAUSED** awaiting owner sign-off.

## Role Cadences and Status

- `manager`: cadence `every_30m_at_00_30`, status `STATUS_PAUSED`, task file `tasks/manager/TASK.md`
- `narrative`: cadence `every_30m_at_15_45`, status `STATUS_PAUSED`, task file `tasks/narrative/TASK.md`
- `systems`: cadence `every_30m_at_05_35`, status `STATUS_PAUSED`, task file `tasks/systems/TASK.md`
- `world_merger`: cadence `every_30m_at_05_35`, status `STATUS_PAUSED`, task file `tasks/world-merger/TASK.md`
- `verifier`: cadence `every_30m_at_25_55`, status `STATUS_PAUSED`, task file `tasks/verifier/TASK.md`
- `playthrough`: cadence `every_2h_at_02`, status `STATUS_PAUSED`, task file `tasks/playthrough/TASK.md`
- `sim_harness`: cadence `every_2h_at_32`, status `STATUS_PAUSED`, task file `tasks/sim-harness/TASK.md`

## Dispatch Precedence and Bounds

- Precedence order: governed by `loop/config.json` (`dispatch.precedence`; not restated here per L-23)

- Anti-starvation bound: 4
- Governance reserved capacity: 1
- Operating cost measure: `wakes_per_hour_and_tokens_per_round`
- Analysis corpus count: 19 files

## Active Grouped Skill Paths (ADR-012)

- `skills/combination_pricing`
- `skills/completeness_audit`
- `skills/dimension_challenge`
- `skills/representation_audit`
- `skills/research/meta_analysis`
- `skills/review/adversarial_challenger`
- `skills/review/autonomous_improvement_loop`
- `skills/review/component_gap_detection`
- `skills/review/correction_loop`
- `skills/review/instance_extension`
- `skills/review/loop_design`
- `skills/review/pillar_breadth_audit`
- `skills/review/spec_governance_and_hygiene`
- `skills/revisit_derivation`
- `skills/seed_draw`
