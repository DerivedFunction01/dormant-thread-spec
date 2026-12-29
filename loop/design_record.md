# Loop design record: dormant-thread-spec founding loop

| Field | Value |
|---|---|
| loop | dormant-thread-spec founding loop |
| commissioned_by | owner, through the conversion programme that founded this repo |
| designer | begin-programme coordinator seat |
| verifier | Verifier role |
| chair | Manager role |
| design_verdict | incomplete |

## Act 1: Charter

| Field | Value |
|---|---|
| work_class | the content classes of the dormant storyline corpus, as registered in assets/classes.json |
| mode_per_class | per class, from the class register's work modes and temporal modes: finite classes are once-and-done; open classes are continuous |
| never_amend | the single-owner rule, the ADR-002 protagonist body ruling, and the canonical-form rules |
| adopted_by | owner direction releasing the begin programme |

**Verdict: judgment-closed.** The charter's fields rest on the class register and the repo's standing contracts, read in this act.

## Act 2: Owed-set register

| Field | Value |
|---|---|
| item_identity_fields | ledger row id; class id; register row id |
| dimensions | the completeness map's finding and drift classes, and the dimension registers of the open classes |
| dimension_seeding | external: seeded from the predecessor incident history, then from the intake extraction audit over the predecessor's two governance documents (classes F13 to F16 and drift rows D8 to D10 adopted there; the remainder of the extraction stands as ledger rows, proposed and refused or deferred on the record) |

Recompute: the owed set is the ledger. Tally at this act: 163 rows (closed 5, implemented_unverified 2, open 8, todo 148). Every owed item carries one of those states, so the counts sum to the total by construction of the tally verb.

**Verdict: recompute-closed.**

## Act 3: State schema

| Field | Value |
|---|---|
| schema_home | docs/lifecycle.md (item states and their transitions); enums/vocabularies.json (the item_state vocabulary); assets/classes.json (per-class work modes) |
| adequacy_ruling | the lifecycle's state set, transition table, terminal states, and closure evidence classes state what a round may conclude about an item; the two-axis declaration (work mode and temporal mode per class) stands in docs/expansion.md |
| ruled_by | the founding contracts, owner-ruled at the contract scaffold |

**Verdict: judgment-closed.**

## Act 4: Scheduling declaration

| Field | Value |
|---|---|
| aging_function | idle_draw_weight rises with time inactive (loop config dispatch block) |
| task_length_p50 | not stated: no measured task-length distribution stands in the repo (BEGIN-04) |
| task_length_p90 | not stated: no measured task-length distribution stands in the repo (BEGIN-04) |
| horizon_read | not stated: derived with the sizing fields under BEGIN-04 |
| starvation_bound | 4 (loop config anti_starvation_bound) |
| weights | idle_draw_weight rises_with_time_inactive; the dispatch precedence list stands in loop config's dispatch block and is not restated here |
| layer_declarations | each role's layer (generation/execution or review/coordination, under the supervision rules' layer test) stands in loop config's roles block; the design record's Act 7 producer listing is the roster classification and does not restate the dispatch layers |
| review_share | recomputed from the role roster's layer and cadence declarations: 36.4 percent before the balance re-pricing, 17.6 percent after it, against the cap declared in loop config's balance block (0.2); the re-pricing reduced the Manager cadence to hourly and the Verifier cadence to every two hours, the Manager yielding least because its wakes open and close rounds as chair, the Verifier's round-close verification standing covered at the lower cadence by the per-round falsification quota |
| exception_sampling_lane | verifier, declared in loop config's balance block; the falsification quota and closed-item sampling of checklists/round-checks.md are its standing work |
| playthrough_span | declared on the playthrough role's row in loop config: the storyline graph and all slices per wake |

**Verdict: incomplete.** The dispatch declaration that stands is recorded; the three sizing fields are charged to BEGIN-04 rather than invented.

## Act 5: Memory map

| Tier | Home | Consolidation trigger | Retirement |
|---|---|---|---|
| working record | the registers (assets/, enums/) and the defect ledger (ledger/defects.jsonl with its generated STATUS) | per-round, by the owning role | superseded rows transition in the ledger; registers update in place |
| round record | loop/round_ledger.jsonl | appended per round, never rewritten | stands as the loop's history |
| archive | archive/ (dated governance records and predecessor evidence) | on retirement of a surface | never deleted; ownership per archive/OWNERSHIP.md |

| Field | Value |
|---|---|
| round_open_read_set | the analysis corpus manifest in loop config (the corpus enumeration), the registers, and the completeness map |
| memory_map_home | docs/organization.md and docs/lifecycle.md |

**Verdict: judgment-closed.**

## Act 6: Frozen sets custody

| Set | Identity and version | Cases | Custody hash | Custodian |
|---|---|---|---|---|
| regression set | docs/instances/regression_cases.json, schema_version 1.2.0 | 11 | sha256 2305dcd46de7f2492716944d7b49c49b89547ed4e4621152df6eac751f7ff0b0 | not named (BEGIN-01) |
| evaluation set | verifier calibration set | none stands in the tree | none | not named (BEGIN-01) |

**Verdict: incomplete.** Custody cannot close by recompute while no custodian is named; charged to BEGIN-01.

## Act 7: Role roster

| Field | Value |
|---|---|
| producer_roles | Manager, Systems, World-Merger, Narrative, Playthrough, Sim-Harness (docs/roles.md) |
| verifier_role | Verifier |
| chair_role | Manager |
| rubric_visibility | the Verifier's checklists and the gate are in-tree and readable by every role |
| independence_ruling | the roles place states the separation: the Verifier verifies independently of the producing roles, and a dimension challenge is run by a challenger other than the register's maintainer; the founding challenges in this programme were run under that rule. This record's designer is the coordinator seat; its verifier stands as the Verifier role, whose founding-gate closures are the verification record for this design |

Executed text, recorded under the loop design act 7 form as amended (each role's executed text named on the roster, its standing cadence and empty-queue act verified standing in it). The four-shape inspection established the carriage as it actually runs (SYNC3-03, corrected form): each Drive schedule's bootstrap reads the role's canonical body for its Step 1 gate check, then executes the payload's `on_trigger_prompt` as the operative mandate. Under the landed law the executed text is the canonical body or a generated export of it; a separately authored parallel operative text is a second authored home for the mandate and a defect of the binding. The verdict stands the same for every role and is recorded per role below; the cure is the payload act and Gemini's reconciliation, not this record.

| Role | Canonical body (the executed text of record) | Executed text as scheduled | Carriage verdict |
|---|---|---|---|
| Manager | `tasks/manager/TASK.md` | the Drive schedule bootstrap's `on_trigger_prompt` (payload), after the body is read for its gate check | defect of the binding: a separately authored parallel operative text executes |
| Narrative | `tasks/narrative/TASK.md` | the Drive schedule bootstrap's `on_trigger_prompt` (payload), after the body is read for its gate check | defect of the binding: a separately authored parallel operative text executes |
| Systems | `tasks/systems/TASK.md` | the Drive schedule bootstrap's `on_trigger_prompt` (payload), after the body is read for its gate check | defect of the binding: a separately authored parallel operative text executes |
| World-Merger | `tasks/world-merger/TASK.md` | the Drive schedule bootstrap's `on_trigger_prompt` (payload), after the body is read for its gate check | defect of the binding: a separately authored parallel operative text executes |
| Verifier | `tasks/verifier/TASK.md` | the Drive schedule bootstrap's `on_trigger_prompt` (payload), after the body is read for its gate check | defect of the binding: a separately authored parallel operative text executes |
| Playthrough | `tasks/playthrough/TASK.md` | the Drive schedule bootstrap's `on_trigger_prompt` (payload), after the body is read for its gate check | defect of the binding: a separately authored parallel operative text executes |
| Sim-Harness | `tasks/sim-harness/TASK.md` | the Drive schedule bootstrap's `on_trigger_prompt` (payload), after the body is read for its gate check | defect of the binding: a separately authored parallel operative text executes |

**Verdict: judgment-closed.**

## Act 8: Telemetry specification

| Field | Value |
|---|---|
| axis_set | the round ledger's axis values |
| starvation_measure | rounds since a class or axis last served, read from the round ledger against the anti-starvation bound in loop config |
| service_measure | tickets closed verified per round, from the round ledger |
| outcome_measure | finding classes closed against the completeness map |
| operating_cost_measure | named in loop config (per-round compute and session cost against the loop's output) |

Stated counts, computed from the predecessor round ledger in this act (rounds before the founding entries):

| Axis | Rounds | Tickets closed verified |
|---|---|---|
| faction_quest_web | 1 | 5 |
| simulation_harness | 1 | 8 |
| story_arc_and_clues | 1 | 7 |
| systems_constants | 1 | 10 |
| verification_gate | 6 | 14 |
| world_lore_and_books | 1 | 12 |

**Verdict: recompute-closed.**

## Act 9: Governance

| Field | Value |
|---|---|
| governance_home | docs/decisions/ (the ADR form), the canonical-form rules in SPEC.md, and ADR-008 for conflicts |
| amendment_budget | not declared (BEGIN-02) |
| cooling_off | not declared (BEGIN-02) |
| kill_switch | the schedules stand paused in loop/schedule_inventory.md; reactivation is an owner decision after the founding gate, recorded as FOUND-OWNER-SIGNOFF |
| kill_gate_admissible_grounds | unset in loop config (BEGIN-02) |

**Verdict: incomplete.**

## Act 10: Rehearsal evidence

| Rehearsal | Executed output | Verdict |
|---|---|---|
| dry round | not executed (FOUND-REHEARSAL-07) | open |
| rollback | not executed (FOUND-REHEARSAL-07) | open |
| probe round | the gate's planted fixtures convict on every gate run, including this act's: L-03S on tests/fixtures/drift_lane_fixture.md and L-16S on tests/fixtures/dimension_challenge_fixture.json | executed |

**Verdict: incomplete.** The dry-round and rollback legs stand charged to FOUND-REHEARSAL-07.

## Act 11: Canary opening

| Field | Value |
|---|---|
| canary_slice | the founding corpus itself: the loop opens on the converted corpus with its schedules paused |
| entry_criteria | the founding gate's closable items closed, its open items ticketed (this programme's record) |
| exit_criteria | the first live round runs under the tree as committed with F11 and F12 fired and the round ledger carrying per-class additions (BEGIN-06) |
| criteria_ruling | recorded here by the coordinator seat; the founding gate checklist carries the item-level state |

**Verdict: judgment-closed.**

## Act 12: Handoff

| Field | Value |
|---|---|
| operating_skill | autonomous_improvement_loop, a starter-owned skill carried by the sync |
| rederivation_spec | spec_governance_and_hygiene, a starter-owned skill carried by the sync |
| rebaselining_cadence | the staleness cadences declared in loop config and the completeness map's cadence column |
| handoff_ruling | the loop hands to steady state with schedules paused; live rounds begin only on the owner's reactivation decision (FOUND-OWNER-SIGNOFF). The design record's incomplete acts (4, 6, 9, 10) stand charged to BEGIN-04, BEGIN-01, BEGIN-02, and FOUND-REHEARSAL-07 respectively |

**Verdict: judgment-closed.**

## Artifact inventory

| Artifact | Form | Consumers | Join key | Challenge route |
|---|---|---|---|---|
| completeness map (checklists/completeness-map.md) | register | Verifier | finding class id | representation audit on its cadence |
| seed register (assets/seeds.json) | register | Manager | seed_id | seed draw and the exhaustiveness challenge |
| generation and lint register (docs/generation-and-lint.md) | register | Systems | surface path, lint row id | gate run |
| defect ledger (ledger/defects.jsonl) | register | all roles | row id | ledger tally and STATUS regeneration |
| dimension registers (assets/dimensions/) | register per open class | World-Merger | class_id | dimension challenge |
| storyline graph (graph/storyline.json) and its generated index and slices (exports/storyline/) | dataset and generated surfaces | Narrative, World-Merger | node id | graph validator |

## Closing verdict

**design_verdict: incomplete.** Acts 4, 6, 9, and 10 stand incomplete, each charged to its ticket (BEGIN-04, BEGIN-01, BEGIN-02, FOUND-REHEARSAL-07). No act's incompleteness is carried as narrative: each names the ticket that owns it.

## Provenance carried from the founding merge

The loop configuration this design governs (loop/config.json) is the predecessor harness's configuration, taken from the Drive schedule exports and re-stamped as an instance act at the founding merge, dated at the merge and not backdated; the founding merge record (ledger/founding/FOUNDING-MERGE-2026-12-28.md) carries the act. The design stands under the tree as committed; no pin stands over it (ADR-012).
