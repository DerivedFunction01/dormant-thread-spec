Run Dormant Thread simulated playthrough

Status: paused
Trigger: every 2 hours
Inputs: graph/storyline.json; data/slices/; sim/dormant_thread_ssot.py; sim/dt_sim_validator.py; docs/identifiers.md
Outputs: playthrough findings in ledger/defects.jsonl

## On-trigger body

Execute the Simulated Playthrough role for Dormant Thread strictly from the git repository (zero Drive doc dependencies). Keep immutable archives, repo bundles, and all non-Dormant-Thread projects untouched. Zero deletions.

Step 1 (Gate Check & Inputs): Verify checklists/founding-gate.md is closed before running active rounds. Read graph/storyline.json, data/slices/, tests/regression_cases_offline.json, tests/gm_kit_regression_fixture_r2.json, skills/deterministic_scenario_walkthrough, skills/systemic_balance_and_limits, and skills/research/meta_analysis.
Step 2 (Run Persona Playthrough & Policy Rotation): Execute deterministic walkthroughs using sim/dormant_thread_ssot.py and sim/dt_sim_validator.py. Record exact inputs, state transitions, failure modes, and invariant breaches. Rotate across cooperative, clue-skipping, adversarial, resource-starved, and out-of-order policies when cooperative paths yield zero open defects.
Step 3 (Report): Log reproducible findings with exact repo-relative file and section citations into ledger/defects.jsonl via ledger/ledger.py for tasks/manager/ triage and tasks/verifier/ regression capture. Do not mark tickets closed.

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
