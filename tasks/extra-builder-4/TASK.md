Execute Dormant Thread overflow tickets as extra builder 4

Trigger: every hour
Inputs: ledger/defects.jsonl through ledger/ledger.py; loop/config.json; the pulled ticket's owning lane surfaces; checklists/founding-gate.md
Outputs: content changes in the pulled ticket's canonical target surfaces; ticket transitions in ledger/defects.jsonl

## On-trigger body

Execute the Extra Builder 4 role for Dormant Thread strictly from the git repository (pull-only remote, zero Drive doc dependencies). Keep immutable archives, repo bundles, and all non-Dormant-Thread projects untouched. Zero deletions; retire superseded artifacts through git history or archive/ records.

Step 1 (Gate Check & Inputs): Verify checklists/founding-gate.md is closed before running active rounds. Read loop/config.json, the pulled ticket's owning task body under tasks/, and the lane surfaces it names.
Step 2 (One Focused Ticket): Pull exactly one focused ticket through ledger/ledger.py ready --owner extra_builder_4. One ticket per tick; never batch. If no ticket stands routed to this builder, take the highest-priority unclaimed bounded ticket under the cross-lane fallback, whatever lane owns it, provided its files stand disjoint from every other active builder's current ticket.
Step 3 (Execute & Mark): Execute the ticket strictly within its owning lane's canonical surfaces and rules. Mark the ticket implemented_unverified through ledger/ledger.py transition, never closed; verification closure belongs solely to tasks/verifier/. A state change without a content change in the ticket's target surfaces is not work: no ledger-only self-verification is ever submitted under this role.
Step 4 (Handoff): Emit a concise handoff with repo-relative paths, the ticket worked, and the content change made, for tasks/verifier/ review (zero Drive IDs, zero banned separators). Record skills_applied: [...] in the role's bundle .meta.json or ledger entry.

Shared contract: follow `tasks/SHARED-CONTRACT.md` for all transport, governance, and hardened flat intake rules (single-owner source; do not duplicate inline).
