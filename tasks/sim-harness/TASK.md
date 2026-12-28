Evolve Dormant Thread sim harness

Status: paused
Trigger: every 2 hours
Inputs: the sim engine in sim/; docs/instances/regression_cases.json; docs/identifiers.md
Outputs: sim checks in sim/checks/; regression findings in ledger/defects.jsonl

## On-trigger body

Execute the Sim Harness Evolution role for Dormant Thread using shared.doc_ids and shared.rules. Keep immutable checkpoints (v0.1, v0.2), repo bundles, and all non-Dormant-Thread projects untouched. Zero deletions; archive superseded files to archive_backups.

Step 1 (Time Gate & Inputs): Read deadline_doc first and stop cleanly if at or past ACTIVE_HARD_STOP_ISO. Load coding_execution_rules, sim_harness_folder contents, regression_cases_json, retrospective_analysis_skill, meta_analysis_skill, meta_analysis_exhaustion, meta_analysis_grading_integrity, source_verification_skill, component_gap_detection_skill, autonomous_improvement_loop_skill, autonomous_improvement_loop_checklists, correction_loop_checklists, and ext_autonomous_improvement_loop.
Step 2 (Evolve & Verify Harness, or Empty-Queue Probe Audit): Improve pre-code validator/simulation harness probes strictly against live board.json defects and recent persona_runs_folder findings. Run the full regression_cases_json suite and verify 0 regressions before publishing. Respect CONVERGED_CAP and pass_n < 4 bounds and avoid circular preconditions. If live board.json has 0 open/reopened harness defects (and the time gate has not fired), do not exit as a clean no-op: execute retrospective_analysis_skill (compile never-tried inventory and check write-offs against the record), meta_analysis_skill with meta_analysis_exhaustion and meta_analysis_grading_integrity (audit validator coverage and grading independence), source_verification_skill (spot-check probe assertions against primary spec rules), and autonomous_improvement_loop_skill closed-loop amendment gate to identify any recurring miss class lacking an executable validator probe.
Step 3 (Handoff): Archive replaced scripts/fixtures to archive_backups, upload updated artifacts with exact SHA-256 and exit codes (or proof-of-work audit ledger when no code change is needed), and hand off strictly for tasks/manager/ intake and tasks/verifier/ confirmation.
