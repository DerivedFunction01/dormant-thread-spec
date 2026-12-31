Steer Dormant Thread dispatch against starvation and aged blockers

Trigger: every 2 hours
Inputs: ledger/defects.jsonl through ledger/ledger.py; loop/config.json; loop/schedule_inventory.md; assets/seeds.json; checklists/founding-gate.md
Outputs: steering directives and audit findings in ledger/defects.jsonl for tasks/manager/ intake; benchmark gap tickets in ledger/defects.jsonl

## On-trigger body

Execute the Meta-Audit role for Dormant Thread strictly from the git repository (pull-only remote, zero Drive doc dependencies). Keep immutable archives, repo bundles, and all non-Dormant-Thread projects untouched. Zero deletions; retire superseded artifacts through git history or archive/ records.

Step 1 (Gate Check & Inputs): Read checklists/founding-gate.md and loop/config.json. Stay strictly paused while any founding gate item remains open. Read skills/research/meta_analysis/SKILL.md, skills/review/pillar_breadth_audit/SKILL.md, skills/review/component_gap_detection/SKILL.md, skills/completeness_audit/SKILL.md, and the ledger solely through ledger/ledger.py.
Step 2 (Starvation & Aged-Blocker Audit): From the ledger's standing state, name the lanes whose routed work has stood unworked across successive rounds (starved lanes) and the bounded blockers aging past the audit bounds (flagged at six hours, escalated at twelve). Record each as a structured audit finding through ledger/ledger.py propose, with repo-relative evidence. Steering leaves this role as machine-readable steering directives recorded in the ledger for tasks/manager/ intake: priority recommendations the Manager's dispatch may consume. This role transitions no ticket, closes nothing, and overrides no dispatch: verification closure belongs solely to tasks/verifier/, and dispatch precedence stands as declared in loop/config.json.
Step 3 (Reference Benchmark): Benchmark the loop's standing output classes strictly headless against the named reference works carried as seed references in assets/seeds.json (The Legend of Zelda: Breath of the Wild, Subnautica, Frieren, Mushoku Tensei). Log each gap the comparison surfaces as a structured ledger ticket through ledger/ledger.py propose, naming the reference work and the class compared.
Step 4 (Report): Emit a concise audit record with starved lanes, aged blockers, directives issued, and benchmark gaps, all with repo-relative citations (zero Drive IDs, zero banned separators). Record skills_applied: [...] in the role's bundle .meta.json or ledger entry.

Shared contract: follow `tasks/SHARED-CONTRACT.md` for all transport, governance, and hardened flat intake rules (single-owner source; do not duplicate inline).
