# Canonical form per class

No single file form serves every class, and a template is never a source. The founding specimen is the protagonist body drift (ADR-002): an explicit prose ruling locked the bipedal humanoid form and flagged the drift lines, and the executing faces carried the drift anyway, because nothing downstream was required to read the ruling and no check compared the faces against it.

## (a) Machine-consumed facts: typed JSON under schema

Facts that code, the sim, or a validator consumes live as typed data: one JSON file per domain under `assets/` (for example `assets/protagonist.json`), each validated against a JSON Schema in `data/schemas/`, each field carrying a stable path. A domain whose records multiply as rows rather than as keys takes the dataset form instead: a small declaration file plus one JSONL table per record class, each line a record under its own schema. The spatial domain is the standing example (Layout B): `assets/map.json` carries the declarations stated once, `assets/zones.jsonl` the zone records, `assets/routes.jsonl` the route records, and derived forms (the distance matrix, the rendering, per-zone slices, the zone index) are generated surfaces, never sources.

- JSON, not a Python SSOT module: the consumers are mixed (code, prose, external readers) and the data must stay readable and diffable without importing code.
- Not YAML: implicit typing and formatting drift are the failure class this repo exists to end.
- Code receives values through one accessor module per domain and never restates a literal.

## (b) Prose references, never restates

A spec, lane, or narrative file references the owner by path and field sentinel: `[[ref:assets/protagonist.json#form_factor]]`.

Coverage classes, stated exactly, with no claim extending past them:

- Mechanically resolved: catalogued skill cores, through the instance extension checker. Sentinel resolution is mechanical for that class only.
- Judgment-covered: registers, enumerations, and data files. Over these, the parity scan and the hygiene scan carry the reference discipline, and a finding stands on a reader's recompute, not a resolver's output. The scans flag restated canonical literals outside the owning file, superseded-term pairs scoped to their entity, and sentinels that do not resolve against the canonical inventory; each flag is a judgment-covered finding under lint rows L-01 to L-03, not a resolver verdict.
- Any reference class in neither list stands outside the claim and is named as outside wherever the mechanic's coverage is stated.

The founding superseded pair is quadruped within Prime Body scope (ADR-002). Superseded pairs are declared per entity in the entity's canonical file, so the scan's list is data, not code.

## (c) Templates are renderers only

SPEC summaries, STATUS, and the HTML and Sheet exports are generated from the canonical files through templates, stamped with the configuration fingerprint, and never edited. A template is a view, never a source.

## (d) Narrative prose is owned as prose

Narrative lives in its lane and graph files. The facts inside it (body form, zone, counts, constants) are references under rule (b), not sentences.

Narrative, worldbuilding, cast, faction, and ending work closes only on two separate verdict records, a schema verdict and a creative verdict, each a pass, with the creative verdict issued by an independent verifier distinct from the producer. The checklist definitions and required verdict axes for the creative side stand in the instance declarations the work cites, not in prose here.

## (e) Every canonical JSON declares its completeness status

A canonical JSON is never silently assumed complete. Each one declares a completeness status (vocabulary: `completeness_status` in `enums/vocabularies.json`), recorded in its schema as an `x-completeness` annotation and, for object-shaped files, in the file itself:

- `exhaustive_closed`: the enumeration is complete by ruling. Additions are schema-evolution acts under `docs/schema-evolution.md`, never round work. Example shape: the protagonist file's field set.
- `open_enumerable`: the enumeration is expected to grow. Later passes are supposed to find additions, and the file's contract names where additions come from (which seed supplies, which discovery mode, which challenge) and on what cadence the enumeration is challenged. Example: `assets/classes.json`, whose class list is challenged against the corpus's lanes and the seed register's supplies; a class nobody has looked for is a gap in the challenge, not evidence the list is complete.
- `instance_rows`: the file holds instances under a schema; exhaustiveness is a property of the schema and the admission criteria, not of the current row count.
- `derived_exhaustive`: the file's contents are computed from other canonical files (a coverage grid from its dimension register), so it is exactly as complete as its inputs, and challenging it means challenging its inputs.

The gate carries a check (register row L-22): a canonical JSON with no declared status fails, and an `open_enumerable` file whose declared challenge is past its cadence is stale in the same way an unchallenged dimension register is. The exhaustiveness challenge itself runs per `checklists/json-exhaustiveness.md`.

## (f) Every canonical JSON anticipates its own extension

A schema that cannot say how it would grow forces its future growth into drift. Each canonical schema therefore carries an `x-extension` annotation stating:

- Additional-properties policy, chosen deliberately: closed (`additionalProperties: false`, an undeclared key fails) for registers and canonical data, because key-without-schema is the drift shape; a file that is open by design says so and names the check that still applies to it.
- Anticipated additions: the new keys, enum values, or axes the file's owners already expect later passes may propose (for example, the class register anticipating classes the seed supplies name but no lane has opened yet). Anticipation is not admission: an anticipated key still enters only through the admission criteria in `docs/schema-evolution.md`, but the anticipation list is what the exhaustiveness challenge works from, so a later addition is checked against what was foreseen and what was not. An addition nobody anticipated is the more valuable finding, and the challenge records it as such.
- Reader tolerance: readers ignore keys they do not know (so an admitted key does not break older consumers in the same act), and writers never emit a key the schema does not declare. Enum growth follows the same split: a reader meeting an unlisted enum value treats it as a finding, not a crash and not a silent pass.

## (g) Rulings land as data plus ADR

A ruling or correction lands only as the canonical file change plus its ADR in the same act. A steering document by itself changes nothing, and the gate treats downstream faces that still carry the superseded value as defects. This is the enforcement the body one-pager never had.

## (h) Dynamic values are pointed at, never restated

Enums, dynamic numbers, and counts of things live in exactly one owning file: `enums/vocabularies.json` for vocabularies, the owning register for its rows, the ledger for its counts, loop config for declared values. Prose in any contract surface points at the owner by path or sentinel instead of repeating the value, the list, or the count. A count a generator or tool computes is stated by that tool's output, never in prose. The only prose restatements admitted are a worked example declared as an example, and a founding fact stated with its source named in the same passage. This rule is checked as lint row L-23.

## (i) Two change forms, each surface named to its form

Two change forms stand, and each surface in this repo is named to its form:

- Decision-record form: written once, never edited in substance, changed only by a later record that supersedes it, the superseded record standing. This form binds decision records about data and schema: ADRs in `docs/decisions/`, and admission, refusal, and supersession records, which stand as their own record files under the criteria `docs/schema-evolution.md` states, never as sections inside that document.
- Amending form: a change lands as a present-state edit of the body it amends, its decision standing in the change record, never as a dated layer in the document. This form binds living documents: the contract prose in `docs/` (including `docs/schema-evolution.md` itself, whose body is living prose; the records its criteria govern are not part of its body), the checklists, the registers' governing prose, and `SPEC.md`.

Applying the decision-record form to a living document freezes it into strata; applying the amending form to a decision record destroys the chain a later reader needs. A ruling lands as the data change and its decision record in one act under rule (g); either half alone is an unfinished landing.

## (j) JSON stands in the printed form, and the rule binds the writers

Every authored JSON file in this repo stands pretty-printed: indented, one key per line, key order stable as authored, never minified onto one line, because a one-line JSON makes every diff rewrite the whole file. The printed form is a property of whatever writes the JSON, not a hand-formatting chore: every scripted writer of JSON in this repo (a generator, the ledger tool, the repo graph generator, any tool that emits a JSON file) emits the printed form from its own emit call, an indented dump with stable key order, so a regenerated file never regresses to one line. A hand-authored JSON file is written in the same form. JSONL files keep one record per line; that is their format, not minification. Vendored skill files at the pin are untouched by this rule, whatever their form. The gate verifies the writers' output and the authored files alike (lint row L-25): a JSON file that parses but stands on a single line, where the content is more than a bare empty container, is a finding.

## (k) Authored text carries no banned separators

Authored text in this repo uses no em dash, en dash, middot, bullet glyph, or triple-dash rule as a separator or decoration. Separation is structural: each item stands in its own row, field, or section. Temporary files are cleaned up with a standalone script, never a shell delete command.


## (l) Every register declares a read form

Beside the completeness declaration rule (e) requires, every register declares a read form, one of whole-read, index, slice set, or status surface, and the declaration stands where the register's completeness is declared. A register that passes its declared bound (a row or size bound stated in its own declaration) must ship a generated bounded surface, and consumers read the surface; whole reads are reserved to the register's owner role and to the gate. A register read whole by every consumer is the Drive payload failure in repo form: dozens of surfaces cold-read per tick for one surface's slice.

The founding declarations, each with its bound:

- `assets/classes.json`: whole-read; a generated per-class slice set is mandatory past 100 rows.
- `assets/seeds.json`: whole-read; a generated per-class slice set is mandatory past 100 rows, declared now, before the register's first growth makes the cure expensive.
- `checklists/completeness-map.md`: whole-read; a generated per-role extract (the rows whose detector a role owns or invokes) is mandatory past 100 rows.
- `loop/round_ledger.jsonl`: whole-scan by its owner and the gate; a generated per-round status surface, in the ledger STATUS pattern, is mandatory past 50 rounds.
- `ledger/defects.jsonl`: no change; its generated `ledger/STATUS.md` already is the bounded form, and it is the pattern the other registers copy.
- `graph/storyline.json`: index and slice set, generated at founding (`exports/storyline/`, generator in the generation register), because it is the repo's largest cold read and no consumer needs all of it at once.
- `enums/vocabularies.json` and `loop/pin-manifest.json`: whole-read stands, recorded as a decision, not an oversight. The vocabulary is small and closed by design; the pin manifest is read whole because pin verification is a whole-manifest act.
