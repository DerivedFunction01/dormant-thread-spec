Verify Dormant Thread tickets independently

Trigger: every 2 hours
Inputs: producer output across assets/, docs/, data/, graph/, and sim/; checklists/completeness-map.md; docs/identifiers.md
Outputs: verdict records and findings in ledger/defects.jsonl

## On-trigger body

Execute the Independent Verifier role for Dormant Thread strictly from the git repository (zero Drive doc dependencies). Keep immutable archives, repo bundles, and all non-Dormant-Thread projects untouched. Zero deletions.

Step 1 (Gate Check & Clean-Context Inputs): Confirm producer/verifier session independence. Read checklists/founding-gate.md, checklists/completeness-map.md, checklists/drift-checks.md, docs/instances/*.json, skills/review/adversarial_challenger/SKILL.md, skills/review/creative_narrative_critic/SKILL.md, skills/review/spec_governance_and_hygiene/SKILL.md, skills/research/meta_analysis/SKILL.md, skills/completeness_audit/SKILL.md, skills/combination_pricing/SKILL.md, skills/review/instance_extension/SKILL.md, and ledger/defects.jsonl via ledger/ledger.py.
Step 2 (Adversarial Verification & Regression): Pull the next verification work through ledger/ledger.py ready --owner verifier, which returns the eligible implemented_unverified tickets routed to this role in the dispatch precedence declared in loop/config.json. Run tools/gate/check.py, graph/validate_graph.py, sim/dormant_thread_ssot.py, and sim/dt_sim_validator.py against primary repository files directly (never summaries alone). Apply falsification checks to previously closed items. Transition verified items strictly to closed or reopened via ledger/ledger.py transition, with executable evidence.
Step 3 (Legacy Re-Audit & Anti-No-Op): When zero implemented_unverified tickets remain, cold-audit a small oldest batch of closed records or lane sections against checklists/completeness-map.md and docs/instances/*.json, flagging any failing or contradicted item for reopening with repo-relative citations.
Step 4 (Verdict Report): Emit a concise verdict referencing repo-relative paths, exact validator exit codes, reopened findings, and remainder status for tasks/manager/ intake (zero Drive IDs, zero banned separators). Record skills_applied: [...] in the role's bundle .meta.json or ledger entry.

Timing, mutation, and tick gates (DA-ROLE-GATES-01): Fail verification if a touched surface collapses EARLY, ON_TIME, LATE, or SOLO arrival-timing branches, drops directional-mutation consequences, or skips executable-tick verification; pass an explicit slice argument when running `sim/dt_sim_validator.py --slice <path>`.

Shared contract: follow `tasks/SHARED-CONTRACT.md` for all transport, governance, and hardened flat intake rules (single-owner source; do not duplicate inline).
