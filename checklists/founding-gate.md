# Founding gate checklist

No round runs until every item is checked with its evidence named. A checked item without its artefact is unchecked.

## Definition artefacts

- [ ] Checklist completeness map exists and every failure class and drift row names a detector that exists (`checklists/completeness-map.md`).
- [ ] Analysis corpus manifest is enumerated in the loop config at the pin.
- [ ] Seed draw policy is in force with its closed reason vocabularies (`docs/expansion.md`, `enums/vocabularies.json`).
- [ ] Scheduling definition is declared in loop config: dispatch precedence, per-role cadences, anti-starvation bound.

## Canonical layer

- [ ] Every canonical data file validates against its schema in `data/schemas/`.
- [ ] The repo graph generates cleanly: exactly one owns edge per class, constant set, and schema.
- [ ] Sentinel coverage verified in its two classes: catalogued skill cores mechanically resolved by the instance checker; registers, enumerations, and data files judgment-covered by the parity and hygiene scans (no unresolvable reference, no restated canonical literal, no superseded-term pair outside its owning file), with findings standing on recompute. No surface claims a third coverage class.
- [ ] CODEOWNERS is generated from the repo graph, not written by hand.

## Predecessor intake

- [ ] Packet intake act declared and run per predecessor evidence packet: the act maps the packet's content into its three lawful target forms only (seed rows in the seed register, lane spec or slice content in its declared home, findings as ledger rows), and no packet document enters the repo whole. Owner: Manager for seed rows and lane or slice mapping, Verifier for findings to the ledger.
- [ ] Folder-level exhaustiveness challenge stands as part of the intake act: every item in the source folder is accounted for by name in the act's challenge record, with its disposition (mapped to a target form, dispositioned under an existing ruling, superseded and not imported, or blocked with its reason). An enumeration that omits a folder item fails the act, and the challenge is rerun over the full listing before the act closes.

## Registers

- [ ] Class register complete: every content class declared finite or open, with its temporal mode and work modes both stated, and, for open classes, its coverage axes.
- [ ] Dimension registers exist for every open class, each with a founding challenge record.
- [ ] Seed register enumerated: every seed reference a row with extracted and remainder stated.
- [ ] Regression set holds the owner correction register whole, under a named custodian the proposer cannot act as.
- [ ] Verifier calibration set exists and is frozen in the same act as the regression set, under the same custodian.
- [ ] Class register exists as `assets/classes.json` under its schema, every content class declared with kind, temporal mode, work modes, representation form, and owner role; every parked class names its debt figure, interest measure, and unparking rule, or declares no debt because its only interest measure is age.
- [ ] Dimension registers and coverage grids exist for every open class, at their declared locations under their schemas.
- [ ] Every canonical JSON carries its completeness declaration and extension annotation, and the founding exhaustiveness challenge (`checklists/json-exhaustiveness.md`) has run over the whole set, including `assets/classes.json` against the predecessor lane set and the seed supplies, with candidate classes recorded as admissions or refusals.
- [ ] Pin manifest exists at `loop/pin-manifest.json` in the form defined in `docs/loop-definition.md`, and the schedule inventory generates from it and the loop config.

## Rehearsal (executed output, not narration)

- [ ] Planted drift fixture of the protagonist-body class caught by its mapped detector.
- [ ] Fixture round draws a seed under the policy and refuses a seed under the policy; both draw events recorded.
- [ ] Fixture augmentation pass refused by the depth gate: the fixture's yield is recorded as none on every figure (new properties, new dimensions, new relations, connectivity links) and it fails the substantive test in `docs/expansion.md` (no new edge to existing content, no state consequence); the refusal names both the yield figures and the refusing test.
- [ ] Fixture addition refused for an unchallenged dimension register.
- [ ] The dormant-shaped probes (a shallow pass with high prose and zero decisions, a repeat of a closed item under a new label, a drifted canonical value on an executing face) are run as probe rounds, each caught by its mapped detector.
- [ ] Rollback rehearsal executed and recorded.

## Pin

- [ ] Pin manifest written: starter commit, per-file SHA-256 for every skill file the loop may read.
- [ ] Skill set vendored in the repo at the pin; round-open pin verification wired into the gate.
- [ ] A deliberate one-byte change to a vendored file fails the gate (negative test, run once at founding).
- [ ] Instance re-stamp procedure is defined and rehearsed: a pin bump re-runs the instance checker against the new pin's example and accounts for every new declare entry, or the bump act fails.
