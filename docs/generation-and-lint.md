# Generation, indexes, and lint

Anything that does not need to be prose is generated or checked, never maintained by hand. This document is the contract for the generators, the indexes, and the lint and drift checks. Each generated surface has a named generator, named inputs, and a stamp. Each check has a named source of truth and a finding class it raises.

## Generated surfaces register

One row per surface: the surface; its generator with its version and command (both declared in the generator tool's own manifest entry under `tools/`, which is the version and command of record); its inputs; the fingerprint stamp the surface carries; the drift check that guards it; and its owner.

| Surface | Generator (version and command of record in `tools/`) | Inputs | Stamp | Drift check | Owner |
|---|---|---|---|---|---|
| `graph/repo_graph.json` | repo graph generator (`tools/`) | canonical data in `assets/`, `enums/`, the tree's imports and references | configuration fingerprint | L-07 regeneration diff | Systems |
| `CODEOWNERS` | repo graph generator (`tools/`) | `graph/repo_graph.json` owns edges | configuration fingerprint | L-07 regeneration diff | Systems |
| `SPEC.md` tallies and status claims | ledger and graph tools (`tools/`) | `ledger/defects.jsonl`, `graph/` validator output | configuration fingerprint | L-06 fingerprint staleness, L-13 tally in prose | Manager |
| `ledger/STATUS.md` | ledger tool (`tools/`) | `ledger/defects.jsonl` | configuration fingerprint | L-06 fingerprint staleness | Manager |
| Board faces (Sheet, CSV, HTML in `exports/`) | board tool (`tools/`) | board state owned by the tool | configuration fingerprint | L-06 fingerprint staleness | Manager |
| The map (ASCII or SVG in `exports/`) | map renderer (`tools/`) | `assets/map.json`, `assets/zones.jsonl`, `assets/routes.jsonl` | configuration fingerprint | L-07 regeneration diff | World-Merger |
| Distance matrix (in `exports/`) | map renderer (`tools/`) | `assets/map.json`, `assets/zones.jsonl`, `assets/routes.jsonl` | configuration fingerprint | L-07 regeneration diff | World-Merger |
| Zone index and per-zone neighborhood slices (in `exports/`) | index generator (`tools/`) | `assets/zones.jsonl`, `assets/routes.jsonl`, `assets/constants.json` zone IDs, storyline graph zone references | configuration fingerprint | L-07 regeneration diff | World-Merger |
| Schedule inventory (`loop/schedule_inventory.md`) | schedule inventory generator (`tools/schedule_inventory.py`) | `loop/config.json`, grouped `skills/` tree | configuration fingerprint (`Input fingerprint: <sha256>`) | L-06 fingerprint staleness, `tools/schedule_inventory.py --check` | Manager |
| Storyline index and per-act slices (`exports/storyline/`) | storyline index generator (`tools/storyline_index.py`) | `graph/storyline.json` | configuration fingerprint (the input graph's SHA-256, carried in each output) | L-07 regeneration diff | World-Merger |
| Tasks index (`exports/tasks-index.json`) | tasks index builder (`tools/tasks_index.py`) | `tasks/*/TASK.md` | per-task computed hash, carried in the index itself | L-07 regeneration diff, L-27 tasks form scan | Manager |
| Gemini export (`bindings/gemini/export.json`) | tasks index builder (`tools/tasks_index.py`) | `tasks/*/TASK.md`, `bindings/gemini/schedule-config.json` | per-task computed hash, carried in the index itself | L-07 regeneration diff, L-27 tasks form scan | Manager |
| Instance derived views (`docs/instances/<skill>.extensions.md`) | instance checker (`tools/instance_check.py`) | `docs/instances/<skill>.json`, the skill cores under `skills/` | none carried; staleness reads by regeneration (`--check`) | regeneration diff through `tools/instance_check.py --check` | Manager |

The generated tasks index replaces any hand-maintained task manifest: it stands as the recovery record for the tasks place, rebuilt from the canonical task files by its builder, and no hand-maintained task manifest stands in this repo.

The configuration fingerprint is computed from the canonical inputs a surface was generated from. An export or index whose stamp differs from the fingerprint of the current inputs is stale by reading, before any check runs.

Spatial checks over the Layout B tables, all decidable in that form and run by the gate as the tables populate: ID-set agreement across `assets/zones.jsonl`, `assets/routes.jsonl`, the constants zone IDs, and the storyline graph's zone references, with the predecessor ASCII map's ID set carried as a dispositioned list (member, alias, retired) so the agreement check has a canonical set to check against; stated-versus-derived distance coherence within a declared tolerance, reported as a finding and never silently overwritten; symmetry conformance under the semantics `assets/map.json` declares (a reversed duplicate route record is a finding under symmetric semantics); adjacency coherence (a route's endpoints resolve, and a sublocation's routes attach to the sublocation, not silently to its parent); and provenance presence on every record, every position, and every stated distance, which the record schemas carry as required fields. Record conformance runs in the gate now (lint row L-09 over both JSONL tables); the cross-table checks are named here and land with the founding spatial extraction that first populates the tables.

Owner: the Systems role for the register itself. Joins: the lint register below (each row's drift check is a lint row) and the loop config (generator versions stand in their `tools/manifest.json` entries). Independent-challenge route: a regeneration audit run by a challenger other than the register's keeper; a register whose only verifier is its producer carries its claims as unverified.

Named exceptions: a generator that cannot be made deterministic stands here as a named exception with its reason, never silently absent from the register. At founding, no exception stands.

## The regeneration rule

A surface enters the register only after its generator passes the determinism test: run twice in a clean checkout, outputs identical. A generator that cannot be made deterministic is carried on the register's face as a named exception with its reason (above), never silently absent and never admitted as an ordinary row.

Every generated surface is verified by regeneration: the gate reruns the generator into a scratch location and diffs, and the diff includes untracked outputs. A difference between the committed surface and the regenerated one, including a newly generated file that was never committed, is drift, raised as a finding against the surface's owner, never fixed by hand-editing the surface. A diff over tracked files alone does not answer for newly generated files.

## Indexes

An index is a generated surface whose inputs are other files. Index contracts:

- An index entry is a pointer (path, and where relevant a field or section), never a copy of the indexed content. An index that restates content is a second owner in waiting and fails the owns-edge check.
- An index is complete when every file in its declared scope has an entry and every entry resolves. Both directions are checked: unindexed file, dangling entry.
- The index's scope is declared in the index itself as data (the directories and file patterns it covers), so a new file class enters index coverage by a scope change, not by someone remembering.

## Lint and drift checks register

Each check names its source of truth and the finding class it raises (vocabularies in `enums/vocabularies.json`). Checks run in the gate; a check with no register row does not run, and a register row naming a check that does not exist fails the founding gate (see `checklists/completeness-map.md`).

Coverage classes for the reference checks, stated once here and binding on every row that touches references: mechanically resolved references are catalogued skill cores, through the instance extension checker, and no claim extends past them. Registers, enumerations, and data files are judgment-covered: rows L-01, L-02, and L-03 run as parity and hygiene scans over them, and a finding stands on a reader's recompute, not a resolver's output. Any reference class in neither list stands outside the claim and is named as outside wherever coverage is stated; at founding, no third class is claimed.

| ID | Check | Scope | Compares | Source of truth | Finding class | Blocking |
|---|---|---|---|---|---|---|
| L-01 | Sentinel resolution (judgment-covered) | all referencing files | every `[[ref:path#field]]` against its target, by parity scan; a finding stands on a reader's recompute | canonical files | `unresolvable_reference` | yes |
| L-02 | Restated literal (judgment-covered) | all files outside owners | canonical values appearing as literals outside their owner, by hygiene scan; a finding stands on a reader's recompute | `assets/`, `enums/` | `restated_canonical_value` | yes |
| L-03 | Superseded-term pair (judgment-covered) | entity scope, outside owner | superseded terms inside their scoped entity, by hygiene scan; a finding stands on a reader's recompute | pairs declared in the entity's canonical file | `superseded_value_present` | yes |
| L-04 | Owns-edge | repo graph | owns edges per class, constant set, schema | `graph/repo_graph.json` | `drift` | yes |
| L-05 | Value-equal copy | whole tree | owned artefacts duplicated outside their owner | canonical files | `drift` | yes |
| L-06 | Fingerprint staleness | generated surfaces | surface stamps against current input fingerprints | generator register above | `drift` | yes |
| L-07 | Regeneration diff | generated surfaces | committed surfaces against regenerated output, untracked outputs included in the diff | the generators | `drift` | yes |
| L-08 | Vocabulary closure | whole tree | closed-vocabulary values in use against the enums file, including schema mirrors | `enums/vocabularies.json` | `drift` | yes |
| L-09 | Schema conformance | canonical data files | every canonical file against its schema | `data/schemas/` | `drift` | yes |
| L-10 | Key without schema | canonical data files | keys in data absent from the schema | `data/schemas/` | `drift` | yes |
| L-11 | Seed closure | whole tree | seed names in use against the register | `assets/seeds.json` | `drift` | yes |
| L-12 | Index completeness | declared index scopes | index entries against scope, both directions | the index's scope declaration | `drift` | yes |
| L-13 | Tally in prose | facts documents | counts stated in prose against computed counts | owning tools' computed output | `uncomputable_tally` | yes |
| L-14 | Addendum form | whole tree | dated addenda, superseded copies, correction logs | `AGENTS.md` form rules | `governance_by_copy` | yes |
| L-15 | Form mismatch | facts by class | facts held in a representation other than the class's declared form | class register (`assets/classes.json`) | `form_mismatch` | yes |
| L-16 | Dimension challenge currency | round ledger additions | additions against challenge records for their class | class dimension registers | `unchallenged_dimension` | yes |
| L-17 | Dead branch | graph branches | branches marked dead without a recorded ruling | `docs/decisions/`, ledger rulings | `dead_branch_unruled` | yes |
| L-18 | Tried-ledger lookup | dispatch candidates, round open | candidates keyed by trigger and target against the tried ledger | round ledger | `repeat` | yes |
| L-19 | Round substance telemetry | round close | decision delta summed across the round's items; zero is flagged | round ledger | `clean_noop` | no, raises finding |
| L-20 | Blocked aging report | blocked items, per round | blocked items' cited basis and age against the declared bound | ledger | `frozen_blocked_slice` | no, raises finding |
| L-21 | Operating-cost computation | per round | round cost against the measure declared in loop config | loop config | `cost_blindness` | no, raises finding |
| L-22 | Completeness declaration | canonical JSON files | each file's declared completeness status and challenge currency against its cadence | `docs/canonical-form.md` rule (e), class and dimension registers | `drift` | yes |
| L-23 | Restated dynamic value | prose surfaces | enum lists, dynamic numbers, and counts of register-owned things restated in prose, against their owning file | `docs/canonical-form.md` rule (h); the owning file per value | `restated_canonical_value` | yes |
| L-24 | Out-of-repo pointer scan | loop config, schedule records, contract surfaces | normative pointers against the repo boundary; every pointer the loop reads resolves inside the repo | `docs/organization.md` (`loop/` row), `loop/OWNERSHIP.md` | `drift` | yes |
| L-25 | JSON printed form | authored JSON files and scripted writers' output, vendored skill files excluded | a JSON file that parses but stands on a single line, beyond a bare empty container, against the printed form its writer must emit | `docs/canonical-form.md` rule (j) | `drift` | yes |
| L-26 | Prompt-literal scan | role trigger prompt strings | ticket IDs, slice names, freeze lists, or snapshot labels inside prompt strings, against the board and ledger vocabularies | `checklists/completeness-map.md` row D9 | `restated_canonical_value` | yes |
| L-27 | Tasks form scan | `tasks/*/TASK.md` | hash-like hex runs, schedule_id strings, harness identifiers, and minute-mark spacing patterns in canonical task files, against the rule that hashes, harness identifiers, and spacing live only in the generated index and the binding | `tasks/OWNERSHIP.md`, `bindings/gemini/OWNERSHIP.md` | `drift` | yes |
| L-28 | Pin verification (retired, identifier reserved) | none | retired by `docs/decisions/ADR-012-pins-dropped.md`; never reused for a different check | `docs/decisions/ADR-012-pins-dropped.md` | none | no (retired) |
| L-29 | Verb parity (reference resolution, code-ward) | verb surfaces declared in `tools/gate/data/reference-resolution.json` | every verb a declared mandate file or root mandates for the declared tool, against the verbs the tool's source defines (the `add_parser` form); an unreadable declared tool fails closed | the declared tool's source (`ledger/ledger.py`); the data file's declared surfaces | `unresolvable_reference` | yes |
| L-30 | Value parity (reference resolution, value-ward) | dispatch surfaces declared in `tools/gate/data/reference-resolution.json` | every dispatch filter value a declared surface names, against the rows of the declared register under the declared field; a value matching no row is convicted at its site; an unreadable declared register fails closed | the declared register (`ledger/defects.jsonl`) under the declared field (`finding_class`) | `unresolvable_reference` | yes |
| L-31 | Register population | registers declared in `tools/gate/data/register-population.json` | a declared selection key's populated share of its register's rows, against the declared minimum share; an unreadable declared register fails closed | the declared register's rows (`ledger/defects.jsonl`) | `drift` | yes |
| L-32 | Manufactured waits | operative surfaces declared on the checker's face (`tools/gate/check_no_pause_enums.py`): the enum-typed fields of `ledger/defects.jsonl` rows, `loop/config.json`, `assets/**/*.json`, `bindings/**/*.json`, an optional payload | a pause or an awaiting-owner state that an agent attaches to builder work or to a ticket, with no owner instruction behind it: pause-style enum tokens in an operative surface, and bare pause words standing as values of enum-typed fields. The founding-gate token standing alone as a whole string value is a state value, not an instruction, and is not a conviction in that form; embedded in operative instruction text it is a pause order on a struck gate (ADR-019) and is convicted; directives quoted in evidence prose are not operative states and stand outside the scan | the enum-typed fields of the governed surfaces, as authored | `manufactured_pause_enum` | yes |
| L-33 | Anti-boilerplate hard reject | narrative, slice, storyline, and instance authored surfaces (`data/slices/*.json`, `docs/lanes/*.md`, `graph/storyline.json`, `docs/instances/*.json`) | placeholder stubs, restated criteria, and formula-as-story skeletons, under the triggers declared on the checker's face (`tools/gate/check_anti_boilerplate.py`) | the checker's declared trigger classes (INTAKE-12-1) | `placeholder_stub`, `restated_criteria`, `formula_as_story` | yes |
| L-34 | Stale cross-reference | markdown under `docs/`, `checklists/`, `tasks/`, `loop/` (archive excluded) | every `LANE-<X> Sec(tion) N[.M]` citation against the target lane file's declared section headers, across the header forms the lane files carry; a top-level N resolves when N or any N.M stands declared, a subsection N.M only when declared exactly. The same-lane bare `Sec` form stands outside this check's claim: its measured unresolved share is dominated by version-qualified cross-lane citations (`LANE-B v8.4 Sec 14.14`) and merged-regime numbering, so it is named as outside rather than scanned noisily | `docs/lanes/LANE-<X>-*.md` section headers | `unresolvable_reference` | yes |
| L-35 | Slice-pin parity | regression case files carrying `slice_sha256` pins (`tests/regression_cases_offline.json`, `tests/regression_cases_live_only.json`, `docs/instances/regression_cases.json`) | each pin against the SHA-256 of the raw bytes of the slice file its case names; a case file that does not parse fails closed | `data/slices/` files | `drift` | yes |
| L-36 | Ledger enum parity | `ledger/defects.jsonl` | every `state`, `priority`, and `severity` value against the sets declared in `tools/gate/data/ledger-enums.json`, and each row's priority against its declared severity pairing; a row carrying the legacy `status` key at all is convicted, the legacy status mirror having been dropped from the rows and state governing exclusively (ADR-014); the data file's disagreement exemption list stands empty | `tools/gate/data/ledger-enums.json`, governing the rows `ledger/ledger.py` reads | `drift` | yes |
| L-37 | Drive-identifier scan | `ledger/defects.jsonl`, `docs/**/*.md` | tokens of 28+ characters drawn from `[A-Za-z0-9_-]` carrying at least one uppercase letter, one lowercase letter, two digits, and a hyphen or underscore; pure-hex tokens of length 40 or 64 (commit and content hashes) and URLs stand outside the pattern | the repo boundary rule: no Drive identifiers in tracked text; provenance rides repo-relative pointers or declared-absent markers | `drift` | yes |
| L-38 | Banned dash scan | `docs/lanes/*.md` prose lines, code fences excluded | em dash (U+2014) and en dash (U+2013) occurrences | `docs/canonical-form.md` banned separators | `drift` | yes |
| L-39 | Seed-register invariant parity | `sim/dt_sim_validator.py` against `data/slices/slice_04_pioneer_origin_mana_compute.json` | the BOTW and Mushoku invariant set and the XL_S4_01_SPEC parity the validator declares, against slice_04; an unreadable or missing validator fails closed | ledger row GAP-BOTW-13 (the row the checker's face names) | `drift` | yes |
| L-40 | Lane structural hygiene | `docs/lanes/*.md` | mid-file end-of-file sentinels, duplicate H2 and H3 headings, monolithic-evil and author-splice forms, under the triggers declared on the checker's face (`tools/gate/check.py`, `check_l40`) | ledger rows GAP-FRIR-13 and GAP-FRIR-14 (the rows the checker's face names) | `drift` | yes |

## Lint rule form

A lint rule is a register row, not a prose paragraph: rule id, scope (files or classes it applies to), the pattern or comparison it performs, its source of truth, the finding class it raises, and whether it is gate-blocking. Rules are added by adding rows under the admission discipline of `docs/schema-evolution.md` (a rule nobody can name a consumer for is refused; the register is the consumer list for checks).
