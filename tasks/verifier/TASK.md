Verify Dormant Thread tickets independently

Status: paused
Trigger: every 30 minutes
Inputs: producer output across assets/, docs/, data/, graph/, and sim/; checklists/completeness-map.md; docs/identifiers.md
Outputs: verdict records and findings in ledger/defects.jsonl

## On-trigger body

Execute the Independent Verifier role for Dormant Thread strictly from the git repository (zero Drive doc dependencies). Keep immutable archives, repo bundles, and all non-Dormant-Thread projects untouched. Zero deletions.

Step 1 (Gate Check & Clean-Context Inputs): Confirm producer/verifier session independence. Read checklists/founding-gate.md, checklists/completeness-map.md, checklists/drift-checks.md, docs/instances/*.json, skills/review/adversarial_challenger, skills/creative_narrative_critic, skills/review/spec_governance_and_hygiene, skills/research/meta_analysis, and ledger/defects.jsonl via ledger/ledger.py.
Step 2 (Adversarial Verification & Regression): Select eligible implemented_unverified tickets assigned to tasks/verifier/ in ledger/defects.jsonl. Run tools/gate/check.py, graph/validate_graph.py, sim/dormant_thread_ssot.py, and sim/dt_sim_validator.py against primary repository files directly (never summaries alone). Apply falsification checks to previously closed items. Transition verified items strictly to closed or reopened via ledger/ledger.py with executable evidence.
Step 3 (Legacy Re-Audit & Anti-No-Op): When zero implemented_unverified tickets remain, cold-audit a small oldest batch of closed records or lane sections against checklists/completeness-map.md and docs/instances/*.json, flagging any failing or contradicted item for reopening with repo-relative citations.
Step 4 (Verdict Report): Emit a concise verdict referencing repo-relative paths, exact validator exit codes, reopened findings, and remainder status for tasks/manager/ intake (zero Drive IDs, zero banned separators).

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
