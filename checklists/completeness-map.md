# Checklist completeness map

Every failure class (F) and drift row (D) from the conversion retrospective maps to exactly one named detecting instrument. Detector kinds are `checklist_item` (decidable from named evidence, in the correction loop's evidence forms), `code_check` (a named executable), or `judgment` (named judge plus falsification quota). An unmapped class blocks any completeness claim over the set; it never blocks the work itself. A class discovered by an incident takes a register row immediately and a map row at the next forced-gate round. This map is itself checked: a row naming a checklist item or check that does not exist fails the gate.

Face statement: this map's enumeration is history-bound. Its classes are drawn from this loop's predecessor incident history, not yet seeded from outside that history (an external taxonomy, a reciprocal population, or a sibling loop's classes). Until that seeding lands, the map's completeness claim is void, and the map stands as a coverage record over known classes only.

Every row carries the detector's last-fired round and last-caught round and the class's staleness date. A detector that has never fired stands indistinguishable from a broken one until both fields say otherwise; at founding both fields read "never" and each class's staleness date is set at founding.

Owner: the Verifier role. Joins: the round ledger (fired and caught rounds are read from it), the checklists and gate checks each row names, and the class register (rows bind per class where a class register row exists). Independent-challenge route: the completeness-audit skill run by a challenger who did not produce the map; a map whose only verifier is its producer carries its claims as unverified.

## Failure classes

| ID | Class | Detector | Kind | Where it runs | Finding class | Last fired | Last caught | Staleness |
|---|---|---|---|---|---|---|---|---|
| F1 | Shallow or lazy work | Augmentation depth checklist: yield per pass (new properties, dimensions, relations, connectivity links); zero yield is non-advancing | checklist_item | Verifier, per pass | `shallow_work` | never | never | at founding |
| F2 | Drift of single-owner facts | Sentinel coverage over registers, enumerations, and data files is judgment-covered: the parity scan and the hygiene scan (restated-literal scan, superseded-term pair scan scoped per entity as declared in canonical data) carry the reference discipline, and a finding stands on a reader's recompute, not a resolver's output | judgment | Verifier (judge), per round, falsification quota as declared in loop config | `drift` | never | never | at founding |
| F3 | Repeat of closed work | Tried-ledger lookup keyed by trigger and target at dispatch | code_check | Manager, round open | `repeat` | never | never | at founding |
| F4 | Clean no-op rounds | Round substance telemetry: a round closing with zero decision delta across all items is flagged (decision delta is round-substance telemetry here, never a depth measure) | code_check | Manager, round close | `clean_noop` | never | never | at founding |
| F5 | Self-grading and bar-easing | Role separation record; verifier independence check; bar changes are amendment-class acts only | checklist_item | Verifier, per round | `self_grading` | never | never | at founding |
| F6 | Frozen blocked slice | Blocked is a ledger state with a cited basis; blocked aging report | code_check | Manager, per round | `frozen_blocked_slice` | never | never | at founding |
| F7 | Uncomputable tallies | Counts computed by owning tools only; prose count scan over facts documents | code_check | Systems, gate | `uncomputable_tally` | never | never | at founding |
| F8 | Creative starvation | Coverage grid audit: empty cells with no candidate and no draw event age into findings; seed remainder report | checklist_item | Verifier, per cadence | `creative_starvation` | never | never | at founding |
| F9 | Cost-blindness | Operating-cost measure declared in loop config and computed per round | code_check | Manager, round close | `cost_blindness` | never | never | at founding |
| F10 | Governance by copy and addenda | Addendum-form scan (dated addenda, superseded copies inside the tree); single-owner graph check | code_check | Systems, gate | `governance_by_copy` | never | never | at founding |
| F11 | Unchallenged dimensions | Round ledger checked against class registers: an addition with no dimension-challenge record for its class in its round | code_check | Verifier, per round | `unchallenged_dimension` | never | never | at founding |
| F12 | Semantic drift | Judgment review: a meaning change under identical structure that no mechanical check detects. This is the map's known weakest detector and is named as such | judgment | Verifier (judge), per round, falsification quota as declared in loop config | `semantic_drift` | never | never | at founding |

## Drift rows

| ID | Drift | Detector | Kind | Finding class | Last fired | Last caught | Staleness |
|---|---|---|---|---|---|---|---|
| D1 | Constants under multiple owners | Repo graph owns-edge check: exactly one owns edge per constant set | code_check | `drift` | never | never | at founding |
| D2 | Incompatible tallies across surfaces | Tallies computed by owning tools; generated surfaces carry fingerprints | code_check | `uncomputable_tally` | never | never | at founding |
| D3 | Unresolvable version citations | Pin manifest hash recompute at round open; out-of-repo pointer scan | code_check | `drift` | never | never | at founding |
| D4 | Flag ledger unverifiable (prose totals) | Graph validator computes flag counts; prose count scan | code_check | `uncomputable_tally` | never | never | at founding |
| D5 | Board in multiple formats with no owner | Board tool is sole writer; export fingerprint check | code_check | `drift` | never | never | at founding |
| D6 | Doc-graph remedy litigated in prose only | ADR presence check for founding decisions | checklist_item | `governance_by_copy` | never | never | at founding |
| D7 | Superseded value surviving a ruling (protagonist body) | Judgment-covered scan pair: the superseded-term pair scan over the entity's canonical file and its referencing surfaces (Prime Body scope pair is founding), carried by the hygiene scan; a finding stands on a reader's recompute | judgment | `superseded_value_present` | never | never | at founding |

## Judgment-class rows

F2, F12, and D7 are judgment-class at founding, each with the Verifier as named judge and the falsification quota declared in loop config. Any class a future amendment moves to judgment detection is recorded here with its named judge and falsification quota in the same act.
