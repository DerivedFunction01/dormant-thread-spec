# Code-Enforcement Specification

Status: SPEC_ONLY (awaiting separate Implementer and separate Grader; zero validator code changed by spec author).
Scope: Generic, repo-native enforcement checks covering governance invariants transferred from runtime task payloads into `tasks/SHARED-CONTRACT.md`. Zero Drive IDs, zero personal paths, zero hardcoded commit SHAs, zero banned U+2013/U+2014 separators.

## Common Exit Code Contract

- `0`: Pass (zero blocking findings).
- `1`: Fail (one or more blocking rule violations detected; print structured finding lines `<RULE_ID> <path>:<line_or_id> <message>`).
- `2`: Usage or configuration error (missing required input file, unreadable JSON/JSONL, invalid CLI flag).

## Enforceable Rules

### CE-01: Ledger-Only Self-Verification Rejection (`NO_LEDGER_ONLY_SELF_VERIFICATION`)

- **Target home:** `tools/gate/check.py` (or dedicated helper invoked by `check.py` and integrator pre-flight).
- **Input / trigger:** A git commit, patch bundle, or commit range `<base>..<head>` submitted by a builder/producer role.
- **Pass / fail criteria:**
  - **Fail (`1`)** if `git diff --name-only <base>..<head>` is non-empty AND every modified path belongs solely to `{"ledger/defects.jsonl", "ledger/STATUS.md"}` AND at least one ledger row transitions state (for example `todo` -> `implemented_unverified`, `open` -> `implemented_unverified`, or any -> `closed`) OR rewrites its title/note to claim verification/presence without a non-ledger content delta or a checkable repo anchor proof (explicit verified file path + line/symbol checked by an independent verifier role).
  - **Pass (`0`)** if at least one non-ledger repo file (`docs/`, `assets/`, `data/`, `schemas/`, `sim/`, `graph/`, `tools/`, `tests/`) carries a substantive delta, OR the commit is an authorized `verifier`-role closure referencing verified commit/anchor evidence, OR the commit is an authorized integrator `ledger.py integrate` seq allocation with zero state flips.
- **Edge cases:**
  - Whitespace-only or comment-only edits in a non-ledger file used to bypass the check must be flagged as non-substantive (optional AST/strip comparison).
  - Pure `ledger/STATUS.md` regeneration after a prior verified content commit must be allowed only when `ledger/defects.jsonl` has zero state transitions in the same commit.
  - Multi-commit patch bundles: evaluate the net diff `<base>..<head>` and each individual commit.
- **Required unit tests:**
  1. Reject commit touching only `ledger/defects.jsonl` flipping `todo -> implemented_unverified`.
  2. Reject commit touching only `ledger/defects.jsonl` + `ledger/STATUS.md` flipping `todo -> implemented_unverified`.
  3. Reject commit renaming a ledger row title to claim "verified" with no non-ledger delta.
  4. Accept commit with substantive `docs/lanes/*.md` delta + `ledger/defects.jsonl` transition `todo -> implemented_unverified`.
  5. Accept authorized `verifier` closure commit with independent `verifier_session_id != producer_session_id` and valid repo anchor.
  6. Accept pure `ledger.py integrate` seq allocation with zero state transitions.

### CE-02: Section-Number Collision Detection in Lane Docs

- **Target home:** `tools/gate/check.py` (lane hygiene pass).
- **Input / trigger:** All Markdown files matching `docs/lanes/LANE-*.md`.
- **Pass / fail criteria:**
  - Parse every top-level numbered section heading matching `^##\s+(?:Section\s+)?(\d+)(?:\.|:|\s)` outside fenced code blocks.
  - **Fail (`1`)** if any integer section number appears more than once within the same file.
  - **Pass (`0`)** if all top-level numbered section numbers in each lane file are strictly unique (gaps allowed; duplicates banned).
- **Edge cases:**
  - Ignore headings inside triple-backtick fenced code blocks.
  - Do not conflate `## 32. Title` and `## Section 32: Title`: both normalize to section integer `32` and collide.
  - Subsection numbers (`### 32.1`) must be checked for uniqueness within their parent section scope.
- **Required unit tests:**
  1. Pass on file with unique `## Section 1:`, `## Section 2:`, `## Section 3:`.
  2. Fail on duplicate `## Section 32:` appearing twice in the same file.
  3. Fail on mixed syntax collision (`## 32. Foo` and `## Section 32: Bar`).
  4. Pass when duplicate heading text appears only inside a fenced code block.

### CE-03: Drive ID, Personal Path, and Hardcoded Commit SHA Leak Guard

- **Target home:** `tools/gate/check.py` (repository hygiene pass).
- **Input / trigger:** All tracked text files in the repository (excluding `archive/`, binary assets, and an explicit allowlist config in `tools/gate/data/` if needed).
- **Pass / fail criteria:**
  - **Fail (`1`)** if any tracked file matches:
    - Google Drive URL or ID pattern (for example hosted cloud-drive or cloud-document URL schemes, or standalone Drive-style IDs attached to `drive_id`/`folder_id`/`doc_id` keys).
    - Local sandbox/personal absolute path prefixes (working-directory container mounts, macOS/Linux user-home roots, Windows user-profile roots).
    - Hardcoded active commit SHAs inside `tasks/*/TASK.md` or `tasks/SHARED-CONTRACT.md` where dynamic resolution is required.
  - **Pass (`0`)** if zero matches occur outside documented test fixtures explicitly tagged negative.
- **Edge cases:**
  - Exclude `tests/fixtures/` negative test cases from self-convicting normal runs (`--include-fixtures` runs them intentionally).
  - Do not flag SHA-256 content fingerprints (64 hex chars) or git bundle integrity metadata in `ledger/STATUS.md` or generated headers.
- **Required unit tests:**
  1. Fail on a hosted external document URL referencing an out-of-repo ID in `tasks/SHARED-CONTRACT.md`.
  2. Fail on a sandbox container working-dir absolute path in any tracked doc.
  3. Pass on 64-char SHA-256 configuration fingerprint lines.
  4. Pass when negative fixture lives under `tests/fixtures/` and normal mode runs.

### CE-04: Banned Separator Guard (U+2013 / U+2014)

- **Target home:** `tools/gate/check.py` (repository hygiene pass).
- **Input / trigger:** All tracked UTF-8 text files under `tasks/`, `docs/`, `schemas/`, `tools/`, `ledger/`, `SPEC.md`, `README.md`, `AGENTS.md`.
- **Pass / fail criteria:**
  - **Fail (`1`)** if any scanned file contains Unicode en-dash (`U+2013`) or em-dash (`U+2014`).
  - **Pass (`0`)** if zero occurrences are found.
- **Edge cases:**
  - Report exact file path, line number, column number, and codepoint (`U+2013` or `U+2014`) without printing the banned character literally in source or error messages.
  - Skip binary files and `archive/` if configured as immutable history.
- **Required unit tests:**
  1. Fail on line containing `chr(0x2013)` and report line/column.
  2. Fail on line containing `chr(0x2014)` and report line/column.
  3. Pass on ASCII hyphen-minus (`-`) and double hyphen (`--`).

### CE-05: Lane-Ledger Status Parity and State-Transition Guard

- **Target home:** `ledger/ledger.py` + `tools/gate/check.py`.
- **Input / trigger:** `ledger/defects.jsonl`, `ledger/STATUS.md`, and `tools/gate/data/ledger-enums.json`.
- **Pass / fail criteria:**
  - **Fail (`1`)** if any row has a `state` outside the canonical enum in `ledger-enums.json` (including invented pause enums).
  - **Fail (`1`)** if `ledger/STATUS.md` tallies or configuration fingerprint do not match recomputed output from `ledger/defects.jsonl`.
  - **Fail (`1`)** if a producer/builder patch transitions a row directly to `closed` (producers may only mark `implemented_unverified`).
- **Edge cases:**
  - Support both `WT-*` content-addressed worker IDs (no `seq`) and integrated monotonic integer `seq` rows.
  - Treat missing optional metadata fields gracefully while requiring `id`, `state`, and `title`.
- **Required unit tests:**
  1. Reject unknown state enum (for example `paused_waiting`).
  2. Reject stale `ledger/STATUS.md` fingerprint mismatch.
  3. Reject builder commit transitioning `todo -> closed`.
  4. Accept valid `todo -> implemented_unverified` transition with matching regenerated `STATUS.md`.

### CE-06: Producer-Verifier Split Check

- **Target home:** `ledger/ledger.py` (closure command) + `tools/gate/check.py`.
- **Input / trigger:** Any ledger row in state `closed` or transition request `implemented_unverified -> closed`.
- **Pass / fail criteria:**
  - **Fail (`1`)** if `producer_session_id` equals `verifier_session_id`, or if either field is missing on a newly closed row (post-cutover), or if the closing role is not `verifier`.
  - **Pass (`0`)** if `producer_session_id` and `verifier_session_id` are non-empty and distinct, and the closing actor is `verifier`.
- **Edge cases:**
  - Legacy pre-cutover closed rows may be grandfathered via an explicit allowlist of historical IDs so existing closed rows do not break CI; no new IDs may be added to the grandfather list without an ADR in `docs/decisions/`.
- **Required unit tests:**
  1. Reject closure when `producer_session_id == verifier_session_id`.
  2. Reject closure when `verifier_session_id` is empty.
  3. Reject closure attempted by a builder role (`narrative`, `systems`, `world_merger`, `extra_builder_*`).
  4. Accept closure with distinct non-empty IDs and `verifier` role.

### CE-07: Stale-Base and Active-Tip Reconciliation Guard

- **Target home:** `tools/gate/check.py` (or dedicated bundle intake checker).
- **Input / trigger:** Bundle metadata (`base_commit`, `head_commit`, `created_at_utc`) against active repository `HEAD`.
- **Pass / fail criteria:**
  - **Soft warn (exit `0`, warning log)** if bundle age is `> 48h` or `base_commit` is `> 20` commits behind active tip.
  - **Fail (`1`, `STALE_BASE`)** if bundle age is `> 7 days` or `base_commit` is `> 50` commits behind active tip, or if `base_commit` is not an ancestor of active tip history.
  - **Fail (`1`, `METADATA_MISMATCH`)** if `declared_areas` omits any protected path (`tools/gate/`, `ledger/`, `sim/`, `graph/`) present in `git diff --name-only <base_commit>..<head_commit>`.
- **Edge cases:**
  - Compute canonical touched paths strictly from `git diff`, never trusting `declared_areas`.
  - Handle clock skew by rejecting `created_at_utc` more than 10 minutes in the future.
- **Required unit tests:**
  1. Warn on 30-commit lag (exit `0`).
  2. Reject on 55-commit lag (`STALE_BASE`, exit `1`).
  3. Reject on 8-day-old bundle (`STALE_BASE`, exit `1`).
  4. Reject when `declared_areas` omits `tools/gate/check.py` (`METADATA_MISMATCH`, exit `1`).

### CE-08: One-Ticket-Per-Builder and Disjoint Ownership Guard

- **Target home:** `ledger/ledger.py` (optional audit check / `ready` guard).
- **Input / trigger:** Builder commit diff `<base>..<head>` or claim payload.
- **Pass / fail criteria:**
  - **Fail (`1`)** if a single builder commit transitions more than `1` ticket from `todo`/`open` to `implemented_unverified` (unless explicitly tagged as an integrator rollup commit).
  - **Fail (`1`)** if a non-cooldown exception is claimed for re-editing a file modified in the last 3 commits without referencing a failing gate or invariant ID.
- **Edge cases:**
  - Integrator rollup commits combining multiple pre-existing builder bundles are exempt from the 1-ticket cap when tagged with a rollup commit marker.
  - Generated surfaces regenerated by their tool (`docs/instances/*.extensions.md`, `ledger/STATUS.md`) do not count as cross-lane hand edits.
- **Required unit tests:**
  1. Reject builder commit flipping 2 tickets `todo -> implemented_unverified`.
  2. Accept builder commit flipping 1 ticket `todo -> implemented_unverified`.
  3. Accept integrator rollup commit flipping multiple tickets when properly tagged.
