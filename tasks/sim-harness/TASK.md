Evolve Dormant Thread sim harness

Trigger: every 2 hours
Inputs: sim/; tests/; docs/instances/regression_cases.json; tools/gate/check.py; docs/identifiers.md
Outputs: sim checks in sim/ and tools/gate/; regression findings in ledger/defects.jsonl

## On-trigger body

Execute the Sim Harness Evolution role for Dormant Thread strictly from the git repository (zero Drive doc dependencies). Keep immutable archives, repo bundles, and all non-Dormant-Thread projects untouched. Zero deletions.

Step 1 (Gate Check & Inputs): Inspect sim/dormant_thread_ssot.py, sim/dt_sim_validator.py, tools/gate/check.py, graph/validate_graph.py, tests/, docs/instances/regression_cases.json, skills/research/meta_analysis/SKILL.md, and skills/review/instance_extension/SKILL.md.
Step 2 (Evolve & Verify Harness): Pull the next harness work through ledger/ledger.py ready --owner sim_harness; improve pre-code validator and simulation probes strictly against the pulled items and playthrough findings. Run tools/gate/check.py, graph/validate_graph.py, sim/dormant_thread_ssot.py, and sim/dt_sim_validator.py to confirm zero regressions. When zero open harness defects exist, audit probe coverage and grading independence to identify recurring drift classes lacking executable checks.
Step 3 (Handoff): Record updated repo-relative paths, SHA-256 hashes, and exact validator exit codes in the round handoff for tasks/manager/ intake and tasks/verifier/ confirmation (zero Drive IDs, zero banned separators). Record skills_applied: [...] in the role's bundle .meta.json or ledger entry.

Timing, mutation, and tick gates (DA-ROLE-GATES-01): Every sim-harness pass verifies arrival-timing branches (EARLY, ON_TIME, LATE, SOLO), directional-mutation invariants (wakeup/off-screen deltas mutate world state without silent resets), and executable-tick progression using explicit slice arguments when invoking `sim/dt_sim_validator.py --slice <path>`.

Shared contract: follow `tasks/SHARED-CONTRACT.md` for all transport, governance, and hardened flat intake rules (single-owner source; do not duplicate inline).
