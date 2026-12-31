# Verification Pass Report: the 151 implemented_unverified rows (2026-12-31)

Findings first. The independent verification pass over the ledger's implemented_unverified rows is complete in the working tree of `~/workspace/gemini-dormant-repo-plan/repo/` at base `d7d0fbd`, uncommitted, for the parent's gate. Of the 151 rows, **118 closed** on substance re-derived from the tree in this pass, **11 returned to todo** because the cure their flip claimed does not stand in the tree, and **22 remain implemented_unverified**, each named below with its reason. Every closure was stamped through `ledger/ledger.py transition` in the CE-06 form (role `verifier`, a producer session id naming the session or landing that produced the substance, verifier session id `dormant-verification-pass-2026-12-31`). The gate read **0 blocking before and 0 blocking after**; the one form defect in the pass was this pass's own (an em dash in the appended failure titles tripped CE-04; the titles were cured to the register's form and the gate returned to 0). Nothing was committed or pushed, and no schedule, binding, or inventory status was touched. Per-row detail (disposition, evidence, producer session id, Gemini verdict, register states before and after) stands in the companion file `vpass-detail.json` in this directory.

## Tally

| | closed | implemented_unverified | open | todo | total |
|---|---|---|---|---|---|
| Before the pass | 42 | 151 | 7 | 58 | 258 |
| After the pass | 160 | 22 | 7 | 69 | 258 |

The commissioning brief stated 41 closed; the tally read from the tree at `d7d0fbd` at pass start was 42. The pass took the tree's figure.

## Rows closed (118), by verification basis

- **Cited artifact stands at its cited location (77).** The entry, section, contract, or ledger the row's text names was read at that location in the tree: the INTAKE-09 verification-form rows (PRM chains, survivor voices, PROP sections in LANE-E/I/K/L), the GOV-B instance entries and LANE-J/LANE-G contracts, the INTAKE-16 LANE-C sections (headers carry their ticket ids; several stand at renumbered section numbers, the standing renumber form), the gate-era checkers and ledgers behind INTAKE-11-7, 11-8, 12-2, 12-7, 12-8, GOV-A12, GOV-A13, GOV-A15, and the instance dispositions behind UNBLOCK-INST-01, 02, 03, 04, and 06 (retirements with canonical_home pointers; repaired_by_ticket anchors; the instance checker runs clean over all five specs).
- **Numeric recompute (8).** Figures re-derived and matching: Tier B separation ratios 12.00x/12.00x/15.00x inside the canonical 11.99x to 15.00x band (INTAKE-13-1, INTAKE-ADVSYS-2), the watchdog rails summing to exactly 10,240 MB (INTAKE-ADVSYS-1), the BirdNET+ alignment figures (INTAKE-ADVSYS-6), the calibration-lift formula now standing with its break-even counts (INTAKE-ADVSYS-7), LANE-C's 1,860 residents and 75,330 kg (INTAKE-16-3), LANE-E's 11 CORE / 4 OPT counts (INTAKE-ADVWORLD-10), and the binding config's cadences matching loop/config.json (BALANCE-01: manager 1h [0], verifier 2h [25]; the 572a0ff re-issue was the act the cure charge named).
- **Slice and graph recompute (12).** Slice contents re-derived: slice_01 quadruped, UNSPECIFIED, and CONFLICTING counts all zero (INTAKE-15-2, 15-3); slice_02's authored crossing scene (INTAKE-15-4); slice_06's seven authored ending scenes and specified stalemate values (INTAKE-15-1, 15-13, INTAKE-ADVSTORY-6, ADVSTORY-8); an independent breadth-first recompute of slice_05 reachability for STOPPAGE-SEAM-L3 (15 transitions, 8 nodes, 8 reachable, 0 unreachable, matching the row's resolution note and standing down the held 10/39 claim); the storyline clue graph and flag parsing (INTAKE-09-3, GAP-MUSH-12); the Mushoku seed's drawn draw_event (GAP-MUSH-01).
- **Coverage-grid cell populations (5).** Every cell populated with the titled content fields: sites 30/30 (INTAKE-15-6), events 20/20 (INTAKE-16-7), settlements 30/30 (INTAKE-16-8), crafting 25/25 (INTAKE-16-13), npc_backstory 25/25 (GOV-B12).
- **Absence recompute (16).** The defect markers the rows counted at their dates now read zero or stand disambiguated: hedge and scratchpad markers across all lane docs (INTAKE-13-2, INTAKE-ADVSYS-13, ADVSYS-4), UNVERIFIED_TOOL_BLOCKED markers (INTAKE-ADVSYS-3, INTAKE-ADVWORLD-11), placeholder markers in LANE-A (INTAKE-ADVSYS-12), the retired names surviving only in the retirement registry and supersession banners (INTAKE-15-9), the watchdog rail labels disambiguated (INTAKE-13-5, INTAKE-ADVSYS-10), the spliced author names at zero hits (INTAKE-ADVWORLD-6), LANE-K's emotion words and named personas now present against zero-hit claims (INTAKE-ADVSTORY-7, ADVSTORY-9), and this register's own stale-status class (INTAKE-ADVSTORY-3: no closed row carries a status disagreeing with its state; gate L-36 clean).
- **The ticket's own remainder supplied (BEGIN-01).** The regression constitution and the frozen verifier calibration set stand with the verifier as custodian and the producer session named on the constitution's face (`producer-2026-12-28-pass3`); the ticket's remainder was an independent verifier session's sign-off, which this pass is. Closed with that producer id.

## Rows returned to todo (11), with failure evidence

Each row's title now carries the failure in the register's form; the evidence is in `vpass-detail.json`.

- **GOV-A03**: no round-checks item and no bidirectional reconciliation detector stands; the entity-uniqueness checker checks its ledger only.
- **GOV-A04**: the cast parity leg stands nowhere in the pillar_breadth_audit skill (0 hits).
- **GOV-A10**: no archive policy has landed through the contract change form; the ticket stands open by its own terms, and its implemented_unverified state was a drop flip, not a cure the row claims.
- **GOV-A16**: no per-zone decoupled regional arc count or state-delta artifact stands; the zones grid carries no arc counts and the pillar coverage-grading amendment stands nowhere.
- **GOV-A21**: the wiring-matrix completeness check does not stand as a completeness_audit procedure step.
- **GOV-B08**: no engine-question quarantine check stands named anywhere in docs, checklists, or skills.
- **GOV-B27, GOV-B29, GOV-B30, GOV-B31**: the proposed landings (perspective matrix, branch scorecard, niche-fitness floor, missing-perspectives register) stand nowhere in the pillar_breadth_audit or combination_pricing skills (0 hits each).
- **GAP-MUSH-02**: the protagonist.json half stands, the schema half fails: `data/schemas/protagonist.schema.json` carries none of the four fields the row charges.

The pattern in the failures is one class: rows whose titles name a *proposed landing* in a skill (several marked "blocked on vendored-skill amendment route") were flipped to implemented_unverified without the landing ever landing. The flips did not survive recompute; the rows are work orders again.

## Rows left implemented_unverified (22), with reasons

- **INTAKE-09-1**: the there-clearable sub-item; determination in its own section below.
- **Historical fork-register counts (4)**: INTAKE-13-3, INTAKE-ADVSTORY-1, INTAKE-ADVSTORY-2, INTAKE-ADVWORLD-3. Their figures price the fork's pre-repo register, which stands nowhere in this tree; the standing guards against the class (CE-06, the audit-builder-diff verb, the anti-self-grading rules) verify, but the counts themselves cannot recompute here.
- **Partial verification, judgment remainder (13)**: INTAKE-09-5 (cast binding is a judgment seam), INTAKE-11-1 (enforced-bars adequacy), INTAKE-11-6 (cast-density leg not individually evidenced), INTAKE-11-9 (compliance check over all five locked rulings not evidenced; the declaration stands retired and CE-09 covers the body ruling), INTAKE-15-5 (epilogue artifact stands; the in-LANE-K collision cure not evidenced), INTAKE-15-8 (multi-turn exchange adequacy), INTAKE-15-10 (which spine set stands canonical), INTAKE-15-12 (dramatization adequacy), INTAKE-16-15 (no per-archetype bark database artifact), INTAKE-ADVSTORY-4 (CONVERGED_CAP in audit-history contexts; live freeze is a dispatch-state question), INTAKE-ADVSTORY-5 (E1/E3 band form does not recompute), INTAKE-ADVWORLD-1 (the PROP-CHK-09 re-grade is a fork-side act), INTAKE-ADVWORLD-5 (the LANE-L collision neither recomputes nor stands disproven).
- **Founding-baseline evidence only (2)**: DT-PROG-08 and DT-REQ-09; the baseline is their only evidence home and the lane substance behind it is not recomputable in this pass.
- **Judgment-level by its own text (1)**: GOV-B33; the row declares the class covered at judgment level with no mechanical scan, which is critic-layer verification.
- **Split disposition (1)**: UNBLOCK-INST-05; its PROP-CHK-08 retirement half verifies, but its addenda-merge-ceiling half is cured only with GOV-A10, which this pass returned to todo.

## INTAKE-09-1 determination

Register state: **implemented_unverified**, finding class `self_grading`, source the 09 seed-gap audit. It is the only one of the 151 rows carrying **no Gemini verdict**: the six ac7ed99 batches evaluate exactly 150 rows and this row is not among them.

What verifies here: the row's titled act stands in the tree. The `intake_09_1-governance-check` entry stands in `docs/instances/spec_governance_and_hygiene.json`, and the regenerated view (`docs/instances/spec_governance_and_hygiene.extensions.md`, through `tools/instance_check.py`, checker clean) computes it **current**.

What its closure would require: the entry's own summary states the charge the check exists to price: a closure count overstating story completeness, "295 of 309 closed-verified with core story and world iterative depth stopped at pass 1 to 2." That register, the fork's 309-closure register, stands nowhere in this tree; this tree's register is this ledger at 258 rows. The governance check the entry declares can only be executed against the fork-side closure register, and the execution record can only originate from Gemini's intake side. The declaration leg is delivered and verified; the closure evidence is not producible from this tree. The row therefore stays implemented_unverified as **the single there-clearable sub-item**, and no other row's disposition in this pass was held on it.

## Gemini verdict reconciliation (150 verdicts)

The six ac7ed99 batches carry 150 verdicts (115 PASS_CLOSE, 35 FAIL_REOPEN) over 150 of the 151 rows; INTAKE-09-1 carries none. Register state before this pass: all 150 stood implemented_unverified, so no verdict had been acted on in either direction. Gemini's blocker-list figure of 123 divergences does not recompute from any register state this side holds: against the pre-pass register the literal divergence is 150 (every verdict implied a state the register did not carry), and the figure's basis stands nowhere in the batches.

This pass's independent outcomes against the verdicts:

| | Pass closed | Pass returned to todo | Pass left unverified |
|---|---|---|---|
| Gemini PASS_CLOSE (115) | 97 | 4 | 14 |
| Gemini FAIL_REOPEN (35) | 21 | 7 | 7 |

Agreement: 104 of 150 (97 closures Gemini also passed, 7 reopens Gemini also failed). Divergence: 46, in three classes, each handled on this pass's own recompute, never on the verdict:

- **FAIL_REOPEN but closed here (21).** The verdicts were issued against ac7ed99; for these rows the substance landed after that base (the candidate tracks and the later watch landings), and current-tree recompute verifies it. Rows: INTAKE-11-8, 12-3, 12-4, 16-12, 16-13, 16-14, INTAKE-ADVSTORY-8, ADVSTORY-10, INTAKE-ADVSYS-12, GOV-A13, GOV-B01, GOV-B05, GOV-B09, GOV-B14, GOV-B18, GOV-B19, UNBLOCK-INST-01..04, DROP1252-EB2-01.
- **PASS_CLOSE but returned to todo here (4).** GOV-A03, GOV-A10, GOV-A21, GOV-B08: Gemini passed them; recompute shows the charged landing never stood. The pass's failure evidence governs.
- **Verdict one way, pass left unverified (21).** 14 PASS_CLOSE and 7 FAIL_REOPEN rows sit in the left-unverified set above; the pass neither took the verdict's word nor manufactured a contrary one. They stand for a later pass with the reasons recorded per row in `vpass-detail.json`.

## Gate and tree state

Gate: 0 blocking before the pass, 0 blocking after (the CE-04 form defect mid-pass was this pass's own title text and was cured in form; no rule was touched). `ledger/STATUS.md` was regenerated through `ledger.py status` after the transitions. Working-tree delta is exactly `ledger/defects.jsonl` and `ledger/STATUS.md`. Nothing was committed or pushed; the parent gates and lands.
