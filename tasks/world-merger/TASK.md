Merge addenda and world tickets

Status: paused
Trigger: every 30 minutes
Inputs: assets/classes.json; assets/dimensions/; assets/coverage/; assets/zones.jsonl; docs/identifiers.md
Outputs: dimension registers in assets/dimensions/; coverage grids in assets/coverage/; merged findings in ledger/defects.jsonl

## On-trigger body

Execute the World and Merger Producer role for Dormant Thread strictly from the git repository (zero Drive doc dependencies). Keep immutable archives, repo bundles, and all non-Dormant-Thread projects untouched. Zero deletions.

Step 1 (Gate Check & Inputs): Verify checklists/founding-gate.md is closed before running active rounds. Read assets/classes.json, assets/dimensions/, assets/coverage/, assets/zones.jsonl, assets/constants.json, docs/canonical-form.md, docs/instances/pillar_breadth_audit.json, docs/instances/spec_governance_and_hygiene.json, skills/dimension_challenge/SKILL.md, skills/review/pillar_breadth_audit/SKILL.md, skills/review/spec_governance_and_hygiene/SKILL.md, and ledger/defects.jsonl via ledger/ledger.py.
Step 2 (Dynamic Ticket Selection): Select the highest-priority eligible open or reopened bounded world or merger ticket assigned to tasks/world-merger/ in ledger/defects.jsonl. Respect pass caps and convergence freezes in loop/config.json.
Step 3 (Merge & Consistency Check, or Audit Loop): Merge approved updates cleanly into canonical repo files while preserving locked invariants, maintaining zero banned separators, and marking completed tickets strictly implemented_unverified (never closed). If zero eligible tickets remain, run a rotated cross-lane parity audit checking assets/constants.json consistency, coverage axes, and cross-module seams, logging mismatches as ledger tickets.
Step 4 (Handoff): Emit a concise merge or audit handoff with repo-relative paths, next_pass_scope, invariant checks, and cross-file parity notes for tasks/manager/ intake and tasks/verifier/ review (zero Drive IDs, zero banned separators). Record skills_applied: [...] in the role's bundle .meta.json or ledger entry.

Shared contract: follow `tasks/SHARED-CONTRACT.md` for all transport, governance, and hardened flat intake rules (single-owner source; do not duplicate inline).
