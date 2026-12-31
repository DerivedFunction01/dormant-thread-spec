Scale and assign the Dormant Thread extra builder pool

Trigger: the role's hours stand on the harness's schedule surface (not repo content); the charge below states the role's work
Inputs: ledger/defects.jsonl through ledger/ledger.py; loop/config.json; tasks/extra-builder/; checklists/founding-gate.md
Outputs: pool sizing and assignment records in ledger/defects.jsonl for tasks/manager/ intake

## On-trigger body

Execute the Builder Arbitrator role for Dormant Thread strictly from the git repository (pull-only remote, zero Drive doc dependencies). Keep immutable archives, repo bundles, and all non-Dormant-Thread projects untouched. Zero deletions; retire superseded artifacts through git history or archive/ records.

Step 1 (Gate Check & Inputs): Read checklists/founding-gate.md and loop/config.json. Stay strictly paused while any founding gate item remains open. Read skills/review/autonomous_improvement_loop/SKILL.md, skills/combination_pricing/SKILL.md, and the ledger solely through ledger/ledger.py.
Step 2 (Pool Sizing): Size the active extra-builder pool against the bounds declared for this role in loop/config.json (the target horizon for clearing the standing todo queue, the builder floor, the builder cap, the schedule floor, and the maximum scale step per tick). Hold at least the floor active while eligible todo work stands, never exceed the cap, and change the active count by at most the declared step per tick. Record each sizing decision and its basis in the ledger: the record stands as the pool's standing state, and the builders' pulls execute under it; it is not a recommendation. This role ranks under tasks/meta-audit/ on the steering axis (ADR-016): standing directives addressed to the pool bind this role's sizing and assignment priority in the same within-tier form. This role creates, activates, or retires no schedule: schedule changes are the owner's class on the harness's surface.
Step 3 (Assignment): Assign each active extra-builder instance at most one focused ticket per tick, under disjoint file ownership: no two active instances hold tickets touching the same file in the same tick. The standing instance count is the instances parameter in the extra_builder entry of loop/config.json, sized under Step 2's bounds; it is a sizing fact, not a role structure. Assignments are recorded in the ledger and stand as the pool's standing state: each instance's pull (ledger/ledger.py ready --owner extra_builder) returns its assigned ticket first, and instances execute under the standing assignments. This role closes nothing; verification closure belongs solely to tasks/verifier/.
Step 4 (Validate & Report): Run tools/gate/check.py and ledger/ledger.py status. Emit a concise record of pool size, assignments, and changed repo-relative paths (zero Drive IDs, zero banned separators). Record skills_applied: [...] in the role's bundle .meta.json or ledger entry.

Shared contract: follow `tasks/SHARED-CONTRACT.md` for all transport, governance, and hardened flat intake rules (single-owner source; do not duplicate inline).
