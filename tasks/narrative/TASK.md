Execute Dormant Thread narrative tickets

Trigger: every 30 minutes
Inputs: assets/seeds.json; assets/classes.json; docs/lanes/; graph/storyline.json; data/slices/; docs/identifiers.md
Outputs: narrative content in docs/lanes/, graph/storyline.json, and data/slices/; findings in ledger/defects.jsonl

## On-trigger body

Execute the Narrative Producer role for Dormant Thread strictly from the git repository (zero Drive doc dependencies). Keep immutable archives, repo bundles, and all non-Dormant-Thread projects untouched. Zero deletions.

Step 1 (Gate Check & Inputs): Read assets/constants.json, assets/protagonist.json, assets/zones.jsonl, sim/dormant_thread_ssot.py, docs/instances/pillar_breadth_audit.json, docs/instances/correction_loop.json, skills/design/narrative_architecture/SKILL.md, skills/review/creative_narrative_critic/SKILL.md, skills/review/pillar_breadth_audit/SKILL.md, skills/dimension_challenge/SKILL.md (proposing axes), skills/review/correction_loop/SKILL.md, and ledger/defects.jsonl via ledger/ledger.py.
Step 2 (Dynamic Ticket Selection): Pull the next narrative work through ledger/ledger.py ready --owner narrative, which returns the highest-priority eligible open or reopened bounded ticket routed to this role in the dispatch precedence declared in loop/config.json. Skip converged or capped classes per loop/config.json and docs/instances/autonomous_improvement_loop.json.
Step 3 (Author & Validate, or Craft Audit): Update canonical narrative targets in docs/lanes/, graph/storyline.json, or data/slices/ strictly within pre-code scope. Keep timeline, flags, and epistemic provenance consistent with assets/constants.json, assets/zones.jsonl, and sim/dormant_thread_ssot.py. Mark completed tickets strictly implemented_unverified (never closed). If zero eligible tickets remain, run a rotated narrative review pass covering causal beat chains, clue redundancy, setup-to-payoff ledgers, ending exclusivity, and voice rules, logging any gaps through the ledger tool (ledger/ledger.py) for tasks/manager/ intake. On the dimension-challenge cadences declared in loop/config.json, propose candidate axes under skills/dimension_challenge/SKILL.md from the seeds and from analogous classes, naming the seed or analogue each candidate came from, for the World-Merger's dimension registers.
Step 4 (Handoff): Emit a concise handoff with repo-relative paths, modified or audited nodes/flags/beats, next_pass_scope, and verification checks for tasks/verifier/ review (zero Drive IDs, zero banned separators). Record skills_applied: [...] in the role's bundle .meta.json or ledger entry.

Timing, mutation, and tick gates (DA-ROLE-GATES-01): Keep authored beats, commissions, and dialogue consistent across EARLY, ON_TIME, LATE, and SOLO arrival-timing states, record directional-mutation consequences on faction/NPC state per wakeup path, and verify every changed transition aligns with executable-tick windows.

Shared contract: follow `tasks/SHARED-CONTRACT.md` for all transport, governance, and hardened flat intake rules (single-owner source; do not duplicate inline).
