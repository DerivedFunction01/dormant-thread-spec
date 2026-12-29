Run Dormant Thread simulated playthrough

Status: paused
Trigger: every 2 hours
Inputs: graph/storyline.json; data/slices/; sim/dormant_thread_ssot.py; sim/dt_sim_validator.py; docs/identifiers.md
Outputs: playthrough findings in ledger/defects.jsonl

## On-trigger body

Execute the Simulated Playthrough role for Dormant Thread strictly from the git repository (zero Drive doc dependencies). Keep immutable archives, repo bundles, and all non-Dormant-Thread projects untouched. Zero deletions.

Step 1 (Gate Check & Inputs): Verify checklists/founding-gate.md is closed before running active rounds. Read graph/storyline.json, data/slices/, tests/regression_cases_offline.json, tests/gm_kit_regression_fixture_r2.json, skills/design/deterministic_scenario_walkthrough/SKILL.md, skills/design/systemic_balance_and_limits/SKILL.md, and skills/research/meta_analysis/SKILL.md.
Step 2 (Run Persona Playthrough & Policy Rotation): Pull the next playthrough work through ledger/ledger.py ready --owner playthrough, then execute deterministic walkthroughs using sim/dormant_thread_ssot.py and sim/dt_sim_validator.py against the pulled items and the storyline graph. Record exact inputs, state transitions, failure modes, and invariant breaches. Rotate across cooperative, clue-skipping, adversarial, resource-starved, and out-of-order policies when cooperative paths yield zero open defects.
Step 3 (Report): Log reproducible findings with exact repo-relative file and section citations into ledger/defects.jsonl through the ledger tool (ledger/ledger.py) for tasks/manager/ triage and tasks/verifier/ regression capture. Do not mark tickets closed. Record skills_applied: [...] in the role's bundle .meta.json or ledger entry.

Shared contract: follow `tasks/SHARED-CONTRACT.md` for all transport, governance, and hardened flat intake rules (single-owner source; do not duplicate inline).
