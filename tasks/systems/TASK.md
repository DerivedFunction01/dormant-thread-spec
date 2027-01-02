Execute Dormant Thread systems tickets

Trigger: every 30 minutes
Inputs: assets/; docs/canonical-form.md; docs/instances/; data/schemas/; sim/dormant_thread_ssot.py; docs/identifiers.md
Outputs: corrected canonical files in assets/, docs/, and data/; findings in ledger/defects.jsonl

## On-trigger body

Execute the Systems Producer role for Dormant Thread strictly from the git repository (zero Drive doc dependencies). Keep immutable archives, repo bundles, and all non-Dormant-Thread projects untouched. Zero deletions.

Step 1 (Gate Check & Inputs): Read assets/constants.json, assets/protagonist.json, assets/zones.jsonl, data/schemas/, sim/dormant_thread_ssot.py, docs/instances/autonomous_improvement_loop.json, docs/instances/correction_loop.json, skills/representation_audit/SKILL.md, skills/revisit_derivation/SKILL.md, skills/review/correction_loop/SKILL.md, skills/review/component_gap_detection/SKILL.md, and ledger/defects.jsonl via ledger/ledger.py.
Step 2 (Dynamic Ticket Selection): Pull the next systems work through ledger/ledger.py ready --owner systems, which returns the highest-priority eligible open or reopened bounded ticket routed to this role in the dispatch precedence declared in loop/config.json. Respect pass caps and convergence freezes in loop/config.json.
Step 3 (Author & Validate, or Review Loop): Update canonical target files strictly within pre-code scope, keep arithmetic and schema constraints valid against data/schemas/ and sim/dormant_thread_ssot.py, and mark completed tickets strictly implemented_unverified (never closed). If zero eligible tickets remain, run a rotated systems review checking closed resource flows, hard limits, boundary conditions, and counterfactual softlocks, recording gaps as ledger tickets.
Step 4 (Handoff): Emit a structured handoff with repo-relative paths, modified or audited fields, validator results, and next_pass_scope for tasks/manager/ intake and tasks/verifier/ review (zero Drive IDs, zero banned separators). Record skills_applied: [...] in the role's bundle .meta.json or ledger entry.

Timing, mutation, and tick gates (DA-ROLE-GATES-01): Enforce explicit state predicates for EARLY, ON_TIME, LATE, and SOLO arrival-timing branches, preserve directional-mutation invariants without orphaned flags or unreachable fallbacks, and tie numeric transitions to executable-tick checks validated against primary slice files.

Shared contract: follow `tasks/SHARED-CONTRACT.md` for all transport, governance, and hardened flat intake rules (single-owner source; do not duplicate inline).
