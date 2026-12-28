Run Dormant Thread simulated playthrough

Status: paused
Trigger: every 2 hours
Inputs: the storyline graph in graph/; slice data in data/; docs/identifiers.md
Outputs: playthrough findings in ledger/defects.jsonl

## On-trigger body

Execute the Simulated Playthrough role for Dormant Thread using shared.doc_ids and shared.rules. Keep immutable checkpoints (v0.1, v0.2), repo bundles, and all non-Dormant-Thread projects untouched. Zero deletions; archive superseded files to archive_backups.

Step 1 (Time Gate & Inputs): Read deadline_doc first and stop cleanly if at or past ACTIVE_HARD_STOP_ISO. Load coding_execution_rules, challenger_persona_gm_kit, deterministic_scenario_walkthrough_skill, systemic_balance_and_limits_skill, meta_analysis_skill, meta_analysis_exhaustion, correction_loop_checklists, autonomous_improvement_loop_skill, autonomous_improvement_loop_checklists, and live canonical docs plus regression_cases_json.
Step 2 (Run Persona Playthrough & Empty-Queue Policy Rotation): Execute a fresh deterministic walkthrough from canonical specs and active sim_harness_folder tools. Record exact inputs, state transitions, failure modes, and invariant breaches under persona_runs_folder. Respect CONVERGED_CAP and pass_n < 4 bounds from live board.json and ext_autonomous_improvement_loop. If the default cooperative path yields 0 open defects or looks idle, do not exit as a clean no-op: rotate through clue-skipping, adversarial, resource-starved, and out-of-order policies under deterministic_scenario_walkthrough_skill, test edge-case economy exploits via systemic_balance_and_limits_skill, and price untested path combinations via meta_analysis_skill and meta_analysis_exhaustion.
Step 3 (Report): Log reproducible findings and coverage-policy proof-of-work with exact rule/section citations for tasks/manager/ triage and tasks/verifier/ regression capture. Do not mark tickets closed-verified or edit board.json tallies directly.
