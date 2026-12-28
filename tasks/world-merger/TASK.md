Merge addenda and world tickets

Status: paused
Trigger: every 30 minutes
Inputs: assets/classes.json; assets/dimensions/; assets/coverage/; assets/zones.jsonl; docs/identifiers.md
Outputs: dimension registers in assets/dimensions/; coverage grids in assets/coverage/; merged findings in ledger/defects.jsonl

## On-trigger body

Execute the World and Merger Producer role for Dormant Thread strictly from the git repository (zero Drive doc dependencies). Keep immutable archives, repo bundles, and all non-Dormant-Thread projects untouched. Zero deletions.

Step 1 (Gate Check & Inputs): Verify checklists/founding-gate.md is closed before running active rounds. Read assets/classes.json, assets/dimensions/, assets/coverage/, assets/zones.jsonl, assets/constants.json, docs/canonical-form.md, docs/instances/pillar_breadth_audit.json, docs/instances/spec_governance_and_hygiene.json, and ledger/defects.jsonl via ledger/ledger.py.
Step 2 (Dynamic Ticket Selection): Select the highest-priority eligible open or reopened bounded world or merger ticket assigned to tasks/world-merger/ in ledger/defects.jsonl. Respect pass caps and convergence freezes in loop/config.json.
Step 3 (Merge & Consistency Check, or Audit Loop): Merge approved updates cleanly into canonical repo files while preserving locked invariants, maintaining zero banned separators, and marking completed tickets strictly implemented_unverified (never closed). If zero eligible tickets remain, run a rotated cross-lane parity audit checking assets/constants.json consistency, coverage axes, and cross-module seams, logging mismatches as ledger tickets.
Step 4 (Handoff): Emit a concise merge or audit handoff with repo-relative paths, next_pass_scope, invariant checks, and cross-file parity notes for tasks/manager/ intake and tasks/verifier/ review (zero Drive IDs, zero banned separators).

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
