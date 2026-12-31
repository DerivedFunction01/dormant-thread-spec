# Identifier register

Shared identifiers dereferenced by name stand here, one row per name. The register holds names only, never Drive IDs. Each row names the identifier's home surface in this repo where one exists, and carries the declared-absent marker where none does. Canonical surfaces reference an identifier by its name in this register.

| Name | Home surface |
|---|---|
| `active_dispatch_board` | declared-absent: no home surface in this repo |
| `adversarial_challenger_skill` | `skills/review/adversarial_challenger/SKILL.md` |
| `archive_backups` | `archive/` |
| `autonomous_improvement_loop_checklists` | `skills/review/autonomous_improvement_loop/checklists.md` |
| `autonomous_improvement_loop_skill` | `skills/review/autonomous_improvement_loop/SKILL.md` |
| `board_json` | declared-absent: no home surface in this repo |
| `board_sheet` | declared-absent: no home surface in this repo |
| `canonical_constants_zone_lock` | `assets/constants.json` |
| `challenge_log_generated` | declared-absent: no home surface in this repo |
| `challenger_persona_gm_kit` | declared-absent: no home surface in this repo |
| `challenger_verdict_template` | `skills/review/adversarial_challenger/templates/challenger_verdict_template.md` |
| `coding_execution_rules` | declared-absent: no home surface in this repo |
| `coding_implementation_skill` | declared-absent: no home surface in this repo |
| `component_gap_detection_skill` | `skills/review/component_gap_detection/SKILL.md` |
| `component_gap_requirements_matrix` | `skills/review/component_gap_detection/references/requirements-matrix-template.md` |
| `consumer_state_json` | declared-absent: no home surface in this repo |
| `correction_loop_checklists` | `skills/review/correction_loop/checklists.md` |
| `correction_loop_skill` | `skills/review/correction_loop/SKILL.md` |
| `creative_narrative_critic_audit` | declared-absent: no home surface in this repo |
| `creative_narrative_critic_checklist` | declared-absent: no home surface in this repo |
| `creative_narrative_critic_skill` | `skills/review/creative_narrative_critic/SKILL.md` |
| `deadline_doc` | `archive/DORMANT-THREAD-DEADLINE-2026-12-28.md` |
| `deterministic_scenario_walkthrough_skill` | `skills/design/deterministic_scenario_walkthrough/SKILL.md` |
| `dormant_thread_root` | `repo root` |
| `dormant_thread_ssot_py` | declared-absent: no home surface in this repo |
| `dt_sim_validator_py` | declared-absent: no home surface in this repo |
| `ext_adversarial_challenger` | `docs/instances/adversarial_challenger.json` |
| `ext_autonomous_improvement_loop` | `docs/instances/autonomous_improvement_loop.json` |
| `ext_correction_loop` | `docs/instances/correction_loop.json` |
| `ext_pillar_breadth_audit` | `docs/instances/pillar_breadth_audit.json` |
| `ext_spec_governance_and_hygiene` | `docs/instances/spec_governance_and_hygiene.json` |
| `harness_evolution_backlog` | declared-absent: no home surface in this repo |
| `instance_extensions_folder` | `docs/instances/` |
| `kanban_board_folder` | declared-absent: no home surface in this repo |
| `kanban_board_zip` | declared-absent: no home surface in this repo |
| `legacy_challenge_log_readonly` | `archive/CHALLENGE-LOG.md` |
| `live_lanes_manifest_r24` | declared-absent: no home surface in this repo |
| `meta_analysis_exhaustion` | `skills/research/meta_analysis/exhaustion.md` |
| `meta_analysis_grading_integrity` | `skills/research/meta_analysis/grading-integrity.md` |
| `meta_analysis_ruleset` | `skills/research/meta_analysis/SKILL.md` |
| `meta_analysis_skill` | `skills/research/meta_analysis/SKILL.md` |
| `narrative_architecture_skill` | `skills/design/narrative_architecture/SKILL.md` |
| `persona_runs_folder` | declared-absent: no home surface in this repo |
| `pillar_breadth_audit_skill` | `skills/review/pillar_breadth_audit/SKILL.md` |
| `readme_index` | `README.md` |
| `regression_cases_json` | `docs/instances/regression_cases.json` |
| `retrospective_analysis_skill` | declared-absent: no home surface in this repo |
| `review_family_census_md` | declared-absent: no home surface in this repo |
| `sds_zip_76914432` | declared-absent: no home surface in this repo |
| `sim_harness_folder` | declared-absent: no home surface in this repo |
| `slice_01_act1_opening_json` | `data/slice_01_act1_opening.json` |
| `slice_02_act1_to_act2_transition_json` | declared-absent: no home surface in this repo |
| `slice_03_act2_regional_loops_json` | declared-absent: no home surface in this repo |
| `slice_04_pioneer_origin_mana_compute_json` | declared-absent: no home surface in this repo |
| `slice_05_zero_battery_failure_recovery_json` | declared-absent: no home surface in this repo |
| `slice_06_act3_endings_matrix_r20_json` | declared-absent: no home surface in this repo |
| `source_verification_skill` | declared-absent: no home surface in this repo |
| `spec_governance_and_hygiene_checklists` | `skills/review/spec_governance_and_hygiene/checklists.md` |
| `spec_governance_and_hygiene_skill` | `skills/review/spec_governance_and_hygiene/SKILL.md` |
| `spec_sync_json` | declared-absent: no home surface in this repo |
| `supervision_rules_md` | declared-absent: no home surface in this repo |
| `sync_manifest_md` | declared-absent: no home surface in this repo |
| `sync_state_json` | declared-absent: no home surface in this repo |
| `systemic_balance_and_limits_skill` | `skills/design/systemic_balance_and_limits/SKILL.md` |
| `workspace_rules_and_bundles` | declared-absent: no home surface in this repo |
| `PROP-CHK-04` | `docs/instances/regression_cases.json` |
| `PROP-CHK-06` | `docs/instances/autonomous_improvement_loop.json` |
| `PROP-CHK-07` | `docs/instances/spec_governance_and_hygiene.json` |

Owner: the Manager role for the register's rows. Joins: the canonical tasks in tasks/ (identifiers dereferenced by name in task bodies) and the Gemini binding in bindings/gemini/ (joined by task folder name). Independent-challenge route: a register audit by a challenger other than the Manager, recomputing each row's home surface against the tree.
