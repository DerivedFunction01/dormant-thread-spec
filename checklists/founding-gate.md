# Founding gate checklist

No round runs until every item is checked with its evidence named. A checked item without its artefact is unchecked.

## Definition artefacts

- [x] Checklist completeness map exists and every failure class and drift row names a detector that exists (`checklists/completeness-map.md`).
- [x] Analysis corpus manifest is enumerated in the loop config at the pin.
- [x] Seed draw policy is in force with its closed reason vocabularies (`docs/expansion.md`, `enums/vocabularies.json`).
- [x] Scheduling definition is declared in loop config: dispatch precedence, per-role cadences, anti-starvation bound.

## Canonical layer

- [x] Every canonical data file validates against its schema in `data/schemas/`.
- [x] The repo graph generates cleanly: exactly one owns edge per class, constant set, and schema. Verified by recompute at founding: every canonical file has exactly one distinct owner in graph/repo_graph.json; four register surfaces carry a second owns edge naming the same owner from the registers table, and CODEOWNERS carries one line per file.
- [x] Sentinel coverage verified in its two classes: catalogued skill cores mechanically resolved by the instance checker; registers, enumerations, and data files judgment-covered by the parity and hygiene scans (no unresolvable reference, no restated canonical literal, no superseded-term pair outside its owning file), with findings standing on recompute. No surface claims a third coverage class. Evidence: the judgment leg's scans ran in this programme (the gate and the merge's scrub verification, findings standing on recompute); the mechanical leg ran in the unblock pass, the instance checker executed from the starter's machinery against the registry entry the spec seat landed, with derived views written at `docs/instances/{skill}.extensions.md` (ledger record INSTANCE-CHECK-2026-12-28: 29 entries enumerated over five specs, every entry assigned its computed state). The non-current entries the mechanical leg convicted stand cured for `spec_governance_and_hygiene` under the re-stamp rehearsal (RE-STAMP-REHEARSAL-2026-12-28) and charged to tickets UNBLOCK-INST-01 through UNBLOCK-INST-06 for the remaining specs; the wait on the registry entry is discharged (UNBLOCK-DISCHARGE-2026-12-28).
- [x] CODEOWNERS is generated from the repo graph, not written by hand.

## Predecessor intake

- [x] Packet intake act declared and run per predecessor evidence packet: the act maps the packet's content into its three lawful target forms only (seed rows in the seed register, lane spec or slice content in its declared home, findings as ledger rows), and no packet document enters the repo whole. Owner: Manager for seed rows and lane or slice mapping, Verifier for findings to the ledger.
- [x] Folder-level exhaustiveness challenge stands as part of the intake act: every item in the source folder is accounted for by name in the act's challenge record, with its disposition (mapped to a target form, dispositioned under an existing ruling, superseded and not imported, or blocked with its reason). An enumeration that omits a folder item fails the act, and the challenge is rerun over the full listing before the act closes.

## Registers

- [x] Class register complete: every content class declared finite or open, with its temporal mode and work modes both stated, and, for open classes, its coverage axes.
- [ ] Dimension registers exist for every open class, each with a founding challenge record. `IMPLEMENTED_UNVERIFIED` under BEGIN-05: all 20 remaining open-class registers populated in `assets/dimensions/*.json` grounded in repo lanes (zero L-16S convictions on canonical registers); independent verifier challenge and owner sign-off remain pending (`producer_session_id: producer-2026-12-28-pass2`).
- [ ] Seed register enumerated: every seed reference a row with extracted and remainder stated. Open under MERGE-05: the bare seed-audit references in the lane specifications await the founding seed extraction act charged there.
- [ ] Regression set holds the owner correction register whole, under a named custodian the proposer cannot act as. `IMPLEMENTED_UNVERIFIED` under BEGIN-01: `tests/regression_constitution.md` links `archive/CHALLENGE-LOG.md` under custodian role `verifier`; awaiting independent verifier session (`verifier_session_id != producer_session_id`).
- [ ] Verifier calibration set exists and is frozen in the same act as the regression set, under the same custodian. `IMPLEMENTED_UNVERIFIED` under BEGIN-01: `tests/verifier_calibration_set.json` frozen under custodian role `verifier`; awaiting independent verifier sign-off.
- [x] Class register exists as `assets/classes.json` under its schema, every content class declared with kind, temporal mode, work modes, representation form, and owner role; every parked class names its debt figure, interest measure, and unparking rule, or declares no debt because its only interest measure is age.
- [x] Dimension registers and coverage grids exist for every open class, at their declared locations under their schemas.
- [x] Every canonical JSON carries its completeness declaration and extension annotation, and the founding exhaustiveness challenge (`checklists/json-exhaustiveness.md`) has run over the whole set, including `assets/classes.json` against the predecessor lane set and the seed supplies, with candidate classes recorded as admissions or refusals. Founding record: ledger/founding/FOUNDING-EXHAUSTIVENESS-2026-12-28.md (no candidate class proposed; no refusal owed).
- [ ] Schedule inventory generates from the loop config and the schedule records. `IMPLEMENTED_UNVERIFIED` under BEGIN-03: `tools/schedule_inventory.py` implemented (version 1.0.0) and `loop/schedule_inventory.md` regenerated deterministically with `Input fingerprint: <sha256>`, dynamic review share (<= 20%), grouped ADR-012 skill paths, and zero L-23 restatement findings; `--check` passes, awaiting independent verifier sign-off.

## Rehearsal (executed output, not narration)

- [x] Planted drift fixture of the protagonist-body class caught by its mapped detector. Gate run of this act: L-03S convicts tests/fixtures/drift_lane_fixture.md.
- [ ] Fixture round draws a seed under the policy and refuses a seed under the policy; both draw events recorded. `IMPLEMENTED_UNVERIFIED` under FOUND-REHEARSAL-07: executed and recorded in `ledger/founding/FOUNDING-REHEARSAL-2026-12-28.md`; awaiting independent verifier sign-off.
- [ ] Fixture augmentation pass refused by the depth gate: the fixture's yield is recorded as none on every figure (new properties, new dimensions, new relations, connectivity links) and it fails the substantive test in `docs/expansion.md` (no new edge to existing content, no state consequence); the refusal names both the yield figures and the refusing test. `IMPLEMENTED_UNVERIFIED` under FOUND-REHEARSAL-07: executed and recorded in `ledger/founding/FOUNDING-REHEARSAL-2026-12-28.md`; awaiting independent verifier sign-off.
- [ ] Fixture addition refused for an unchallenged dimension register. `IMPLEMENTED_UNVERIFIED` under FOUND-REHEARSAL-07: `L-16S` conviction of `tests/fixtures/dimension_challenge_fixture.json` recorded in `ledger/founding/FOUNDING-REHEARSAL-2026-12-28.md`; awaiting independent verifier sign-off.
- [ ] The dormant-shaped probes (a shallow pass with high prose and zero decisions, a repeat of a closed item under a new label, a drifted canonical value on an executing face) are run as probe rounds, each caught by its mapped detector. `IMPLEMENTED_UNVERIFIED` under FOUND-REHEARSAL-07: all three probes recorded in `ledger/founding/FOUNDING-REHEARSAL-2026-12-28.md`; awaiting independent verifier sign-off.
- [ ] Rollback rehearsal executed and recorded. `IMPLEMENTED_UNVERIFIED` under FOUND-REHEARSAL-07: `git revert` rehearsal recorded in `ledger/founding/FOUNDING-REHEARSAL-2026-12-28.md`; awaiting independent verifier sign-off.

## Instance discipline

- [x] Instance re-stamp rehearsed: the instance checker re-run against the current canonical accounts for every declare entry, its computed states the record. The rehearsal executed in the unblock pass against the current canonical (ledger record RE-STAMP-REHEARSAL-2026-12-28): every one of the six `spec_governance_and_hygiene` entries accounted for, four re-stamped to the current canonical block hash and two standing overridden under stated dispositions (one under the GOV-A10 ticket, one under UNBLOCK-INST-05), with the checker re-run reading the spec at 4 current, 2 overridden. The wait on the registry entry is discharged (UNBLOCK-DISCHARGE-2026-12-28).
