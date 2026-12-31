# Drift checks checklist

Run in the gate. Each item names its register row in `docs/generation-and-lint.md`; a check that cannot be traced to a row is not run, and a row with no running check fails the founding gate.

- [ ] Sentinel resolution (L-01, judgment-covered): zero unresolvable references, as found by the parity scan on a reader's recompute.
- [ ] Restated literal (L-02, judgment-covered): zero canonical values restated outside their owner, as found by the hygiene scan on a reader's recompute.
- [ ] Superseded-term pairs (L-03, judgment-covered): zero hits outside owning files, as found by the hygiene scan on a reader's recompute (founding pair: quadruped in Prime Body scope).
- [ ] Owns-edge (L-04): exactly one owns edge per class, constant set, and schema in the repo graph.
- [ ] Value-equal copies (L-05): zero owned artefacts duplicated outside their owner.
- [ ] Fingerprint staleness (L-06): every generated surface's stamp matches its current inputs.
- [ ] Regeneration diff (L-07): every generated surface reproduces byte-identical under its generator, with untracked outputs included in the diff.
- [ ] Vocabulary closure (L-08): every closed-vocabulary value in use is listed in `enums/vocabularies.json`.
- [ ] Schema conformance and key-without-schema (L-09, L-10): every canonical file validates; no undeclared keys.
- [ ] Seed closure (L-11): every seed named anywhere is a row in `assets/seeds.json`.
- [ ] Index completeness (L-12): every index covers its declared scope, and every entry resolves.
- [ ] Tally in prose (L-13): zero counts in facts documents that a tool computes.
- [ ] Addendum form (L-14): zero dated addenda or superseded copies inside the tree.
- [ ] Form mismatch (L-15): zero facts held outside their class's declared representation.
- [ ] Dimension challenge currency (L-16): every addition in the round has a challenge record for its class.
- [ ] Dead branch (L-17): zero branches marked dead without a recorded ruling.
- [ ] Tried-ledger lookup (L-18): run for every dispatch candidate at round open.
- [ ] Round substance telemetry (L-19): computed at round close; a zero-delta round is flagged.
- [ ] Blocked aging report (L-20): computed per round; blocked items past the bound are escalated.
- [ ] Operating-cost computation (L-21): computed per round against the declared measure.
- [ ] Completeness declaration (L-22): every canonical JSON declares its status; every open_enumerable file's challenge is within cadence.
- [ ] Restated dynamic value (L-23): no enum list, dynamic number, or register-owned count restated in prose; prose points at the owning file.
- [ ] Out-of-repo pointer scan (L-24): zero normative pointers resolving outside the repo.
- [ ] JSON printed form (L-25): every authored JSON file stands pretty-printed, and every scripted writer emits the printed form from its emit call; no single-line JSON beyond a bare empty container.
- [ ] Prompt-literal scan (L-26): zero ticket IDs, slice names, freeze lists, or snapshot labels inside role trigger prompt strings, checked against the board and ledger vocabularies (map row D9).

## DRIFT-* Class Mapping

Each reconciliation drift class maps explicitly to register rows, failure codes, and active detectors:

- [ ] `DRIFT-CONCURRENT-TALLY`: Maps to `L-13` (tally in prose), `L-19` (round substance telemetry), and `F11` / `F12` audit checks. Active check: generate counts directly from `ledger/defects.jsonl` via `ledger/ledger.py`, `data/slices/`, and `graph/storyline.json` rather than carrying hand-tallied prose counts across concurrent docs.
- [ ] `DRIFT-CONST-MISMATCH`: Maps to `L-02` (restated literal), `L-03` / `L-03S` (superseded-term pairs), `L-08` (vocabulary closure), `L-23` (restated dynamic value), `D1` / `D3` (SSOT constants such as `comm_stage` `0..3` and `mana_compute_origin` `UNSET_ACT1`), and `D7` (ADR-002 bipedal humanoid Prime Body). Active check: `sim/dormant_thread_ssot.py` self-check, tightened `sim/dt_sim_validator.py` (`GM_P6_QUADRUPED_PLAYER`), and tightened `tools/gate/check.py` (`L-03S`).
- [ ] `DRIFT-DOC-STALE-REF`: Maps to `L-01` (sentinel resolution), `L-12` (index completeness), `L-14` (addendum form), and `L-24` (out-of-repo pointer scan). Active check: repo-wide static scan verifying zero Google Drive IDs, zero Drive/Docs URLs, and zero runtime dependencies on loose Drive documents.

## Quarantine Checks

- [ ] Engine-question quarantine (GOV-B08 / Doc B R7, judgment-covered): zero engine lock, camera rig, shader, or mesh specifications inside the core spine (`docs/lanes/`, `assets/`, `data/slices/`, `graph/storyline.json`). Check scope covers headless text and planner specification boundaries only; any concrete engine, renderer, camera, shader, or mesh commitment in core spine surfaces is flagged as a `form_mismatch` defect.
