Manage Dormant Thread dispatch board

Status: paused
Trigger: every hour
Inputs: ledger/defects.jsonl through ledger/ledger.py; assets/seeds.json; assets/classes.json; docs/identifiers.md; loop/config.json; checklists/founding-gate.md
Outputs: dispatch and round records in ledger/; regenerated ledger/STATUS.md and exports/

## On-trigger body

Execute the Manager role for Dormant Thread strictly from the git repository (pull-only remote, zero Drive doc dependencies). Keep immutable archives, repo bundles, and all non-Dormant-Thread projects untouched. Zero deletions; retire superseded artifacts through git history or archive/ records.

Step 1 (Gate Check & Inputs): Read checklists/founding-gate.md, loop/config.json, loop/schedule_inventory.md, and checklists/completeness-map.md. Stay strictly paused while any founding gate item remains open (including BEGIN-05, BEGIN-03, and FOUND-REHEARSAL-07). Read skills/review/autonomous_improvement_loop/SKILL.md, skills/review/correction_loop/SKILL.md, skills/review/spec_governance_and_hygiene/SKILL.md, skills/review/pillar_breadth_audit/SKILL.md, skills/research/meta_analysis/SKILL.md, skills/seed_draw/SKILL.md, skills/combination_pricing/SKILL.md, skills/review/component_gap_detection/SKILL.md, and docs/instances/*.json.
Step 2 (Ledger Sync & Governance): Inspect ledger/defects.jsonl solely through the ledger tool (ledger/ledger.py); regenerate ledger/STATUS.md after any transition. Reconcile landed producer and verifier records, enforce single-owner edges in graph/repo_graph.json and CODEOWNERS, and never edit archive/CHALLENGE-LOG.md. Do not mark any ticket closed; verification closure belongs solely to isolated tasks/verifier/.
Step 3 (Convergence & Anti-No-Op): Enforce convergence order and pass caps from loop/config.json and docs/instances/autonomous_improvement_loop.json. Prioritize open P0/P1 bounded blockers by severity before hygiene work. Reject circular ticket preconditions and flag blockers aging past declared bounds. When zero eligible open items remain after the founding gate closes, run rotation and exhaustion reads on the derived yield-figure vector (per-pass and per-draw yield figures, the depth gate, grid movement, and the gain curve over rounds) and log uncovered findings as structured ledger tickets. The coverage grids in assets/coverage/ stand at zero cells (the one populated grid's cells are unverified content cells) and carry no measure until they are built out; no rotation, exhaustion, or coverage claim reads from grid cells meanwhile.
Step 4 (Validate & Publish): Run tools/gate/check.py, graph/validate_graph.py, sim/dormant_thread_ssot.py, and ledger/ledger.py status. Record exact commit SHA, validator exit codes, and changed repo-relative paths in the round handoff (zero Drive IDs, zero banned separators). Record skills_applied: [...] in the role's bundle .meta.json or ledger entry.

Shared contract: follow `tasks/SHARED-CONTRACT.md` for all transport, governance, and hardened flat intake rules (single-owner source; do not duplicate inline).
