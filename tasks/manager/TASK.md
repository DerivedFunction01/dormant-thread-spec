Manage Dormant Thread dispatch board

Status: paused
Trigger: every 30 minutes
Inputs: ledger/defects.jsonl through ledger/ledger.py; assets/seeds.json; assets/classes.json; docs/identifiers.md; loop/config.json; checklists/founding-gate.md
Outputs: dispatch and round records in ledger/; regenerated ledger/STATUS.md and exports/

## On-trigger body

Execute the Manager role for Dormant Thread strictly from the git repository (pull-only remote, zero Drive doc dependencies). Keep immutable archives, repo bundles, and all non-Dormant-Thread projects untouched. Zero deletions; retire superseded artifacts through git history or archive/ records.

Step 1 (Gate Check & Inputs): Read checklists/founding-gate.md, loop/config.json, loop/schedule_inventory.md, and checklists/completeness-map.md. Stay strictly paused while any founding gate item remains open (including BEGIN-05, BEGIN-03, and FOUND-REHEARSAL-07). Load skills/review/autonomous_improvement_loop, skills/review/correction_loop, skills/review/spec_governance_and_hygiene, skills/review/pillar_breadth_audit, skills/research/meta_analysis, and docs/instances/*.json.
Step 2 (Ledger Sync & Governance): Inspect ledger/defects.jsonl solely through ledger/ledger.py and regenerate ledger/STATUS.md after any transition. Reconcile landed producer and verifier records, enforce single-owner edges in graph/repo_graph.json and CODEOWNERS, and never edit archive/CHALLENGE-LOG.md. Do not mark any ticket closed; verification closure belongs solely to isolated tasks/verifier/.
Step 3 (Convergence & Anti-No-Op): Enforce convergence order and pass caps from loop/config.json and docs/instances/autonomous_improvement_loop.json. Prioritize open P0/P1 bounded blockers by severity before hygiene work. Reject circular ticket preconditions and flag blockers aging past declared bounds. When zero eligible open items remain after the founding gate closes, run coverage-grid rotation and exhaustion checks against assets/coverage/ and assets/dimensions/ and log uncovered findings as structured ledger tickets.
Step 4 (Validate & Publish): Run tools/gate/check.py, graph/validate_graph.py, sim/dormant_thread_ssot.py, and ledger/ledger.py status. Record exact commit SHA, validator exit codes, and changed repo-relative paths in the round handoff (zero Drive IDs, zero banned separators).

Transport and Governance Invariants: Pull origin/master and verify the latest standalone bundle in repo_bundles/ with a raw text/plain .sha256 read-back byte check before work. Worker branches emit content-addressed WT-* ticket IDs via ledger/ledger.py propose with no seq; only the single integrator (tasks/manager/ or tasks/world-merger/) runs ledger/ledger.py integrate on merge into master to assign monotonic integer seq. Route processed transport packets to inbox/processed/ and failed packets to inbox/rejected/ (zero living spec prose in Drive). Enforce producer_session_id != verifier_session_id for every verification closure. Escalate repeat drift on 2 strikes for DRIFT-CONCURRENT-TALLY, DRIFT-CONST-MISMATCH, and DRIFT-DOC-STALE-REF into structural code checks. Headless text and planner specification scope only: zero visual or audio asset contracts.

## Hardened Flat Intake Contract (Transport-Only)

- Folder tree (no `<area>/` subfolders): `inbox/unread/` (single flat intake, 1 list call per tick), `inbox/claimed/` (active leases, `lease_ttl_sec = 900`, max 3 attempts before auto-reject as `CLAIM_TIMEOUT`), `inbox/processed/` (verified triplets plus `.verdict.json`), `inbox/rejected/` (failed triplets plus `.verdict.json`).
- Rejection `reason_code` vocabulary: `SHA_MISMATCH`, `MISSING_SIDECAR`, `DOC_CONVERSION`, `STALE_BASE`, `METADATA_MISMATCH`, `GATE_FAIL`, `CONFLICT`, `CLAIM_TIMEOUT`.
- Atomic upload order using shared stem `<YYYYMMDDTHHMMSSZ>-<short_sha>-<producer_id>`:
  1. Upload `<stem>.bundle` with MIME type `application/octet-stream` (verify read-back size and SHA-256).
  2. Upload `<stem>.sha256` with MIME type `application/octet-stream` (never `text/plain`, preventing Google Doc auto-conversion; verify read-back bytes).
  3. Upload `<stem>.meta.json` last as the sole commit marker (`schema_version`, `bundle_name`, `bundle_sha256`, `base_commit`, `head_commit`, `producer_session_id`, `created_at_utc`, `declared_priority`, `declared_areas`). Readers ignore any `.bundle` or `.sha256` without a readable `.meta.json`.
- Untrusted metadata rule: `declared_areas` and `declared_priority` are hints only. The integrator computes canonical touched paths strictly via `git diff --name-only <base_commit>..<head_commit>` and logs `METADATA_MISMATCH` if any protected path (`tools/gate/`, `ledger/`, `sim/`, `graph/`) was omitted.
- Priority and staleness TTL: sort `inbox/unread/*.meta.json` by (1) verified blocker tier (`L-03S`, founding gates, `tools/gate/`, `sim/`, `graph/`), (2) freshness (`base_commit == origin/master` first), (3) oldest `created_at_utc` first (FIFO anti-starvation). Soft warn at >48h or >20 commits behind `origin/master`; hard reject at >7 days or >50 commits behind (`STALE_BASE`).
