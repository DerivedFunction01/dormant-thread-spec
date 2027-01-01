# Slice and narrative bible integrity scope

Single-owner specification for ticket `SLICE-INTEGRITY-SCOPE-01` (per `ADR-021` (under `docs/decisions/`)).
Defines what integrity means for `data/slices/*.json`, `data/slices/*.md`, and `docs/narrative_bible/*.md` before `tools/gate/check_slice_integrity.py` is strengthened beyond presence, byte count, and banned-separator scans.

## Scope and ownership

- Target surfaces:
  - `data/slices/*.json` (machine-readable vertical slice contracts)
  - `data/slices/*.md` (optional narrative companion notes when present)
  - `docs/narrative_bible/*.md` (canonical narrative bible registers and drafts)
- Current baseline check (`tools/gate/check_slice_integrity.py`): presence (`files_checked >= 4`), UTF-8 byte count, and zero banned separators from `docs/canonical-form.md` rule (k) (em dash, en dash, middot). Pipes are structural Markdown table syntax and are not banned.
- This spec defines the target integrity contract; code updates to `tools/gate/check_slice_integrity.py` remain a separate implementer ticket under 3-role separation.

## Integrity criteria for `data/slices/*.json`

1. **Syntactic validity and printed form**: Every file parses strictly as UTF-8 JSON with no duplicate keys and conforms to `docs/canonical-form.md` rule (j) (multi-line printed form, not a single-line dump).
2. **Required top-level structure**: Each slice declares its slice identifier, title or summary, variable/state declarations (flat scalar initial values only, matching `sim/dt_sim_validator.py` and ADR-021 `ERR_STRUCTURED_INITIAL_VALUE`), nodes/states, and transition edges or outcome hooks.
3. **Internal referential closure**: Every transition source/target node, flag key, and variable key referenced inside a slice resolves to a node, flag, or variable declared in that slice or in the owning canonical register (`assets/`, `enums/vocabularies.json`, `graph/storyline.json`).
4. **Pin parity**: Whenever a regression case file (`tests/regression_cases_offline.json`, `tests/regression_cases_live_only.json`, `docs/instances/regression_cases.json`) pins a slice's raw SHA-256, the pin matches the raw bytes of the slice file (already enforced by lint row L-35).
5. **No unresolved placeholder stubs**: No placeholder tokens (`TBD`, `TODO`, `[insert]`, empty stub descriptions) appear in operative fields (cross-checked by lint row L-33).
6. **Hygiene invariants**: Zero Drive identifiers, zero absolute sandbox paths, zero banned separators (`U+2013`, `U+2014`, `U+00B7`), and zero visual or audio asset contracts (headless scope only).

## Integrity criteria for `docs/narrative_bible/*.md` and `data/slices/*.md`

1. **Non-empty readable UTF-8**: Valid UTF-8 with at least one H1 heading and substantive body prose (never a stub file or truncated dump).
2. **Structural hygiene**: Zero duplicate H2/H3 headings, zero mid-file end-of-file sentinels, and valid Markdown table column counts on every pipe table row.
3. **Reference and anchor discipline**: Every `LANE-<X> Sec N[.M]` citation resolves against the target lane file headers (consistent with lint row L-34), and no prose restates mutable tallies owned by `ledger/STATUS.md` or `assets/constants.json`.
4. **Addendum ban**: Corrections edit the owning section directly rather than appending dated addenda or changelog tails (`AGENTS.md`).
5. **Hygiene invariants**: Zero Drive identifiers, zero absolute sandbox paths, zero banned separators (`U+2013`, `U+2014`, `U+00B7`), and zero visual or audio asset contracts.

## Out of scope for slice integrity

- Literary quality grading, emotional pacing judgment, and voice authenticity remain judgment-class review work (not mechanical checks in `check_slice_integrity.py`).
- Cross-slice physics balance and multi-turn reachability belong to `sim/dt_sim_validator.py` and `tools/gate/check_multiturn_traversal.py`.
- Narrative bible sub-register creation (`BIBLE-REGISTERS-01`) is tracked separately.

## Failure semantics for the future strengthened probe

- Any missing expected slice file, unparseable JSON, structured initial value, broken internal node/variable reference, duplicate heading, or banned separator returns non-zero exit code with exact `file:line` or `file:json_path` evidence.
- Findings are emitted as structured JSON on stdout so the gate runner and verifier can audit without parsing prose.
