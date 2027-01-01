# Round checks

Items named by the completeness map that run per round, by role. Each item states its evidence; a checked item without its evidence is unchecked.

## Manager, round open

- [ ] Tried-ledger lookup run for every dispatch candidate, keyed by trigger and target (F3). Evidence: lookup output per candidate.
- [ ] Out-of-repo pointer scan clean (D3): the gate's L-24 scan over the loop config, the schedule records, and the contract surfaces reports no normative pointer outside the repo.
- [ ] Gap-spec conversion: every adopted or routed gap-spec carries its auto-created dispatch row ID; a gap-spec without a row ID cannot close (G4). Evidence: gap-spec records with row IDs.

## Manager, at disposition

- [ ] Kill-gate proof (F14): every disposition that cuts, defers, or downgrades an item carries a proof citing only the admissible grounds declared in loop config; a rationale citing complexity, effort, volume, or balancing difficulty voids the disposition and restores the item. Evidence: the disposition record with its cited ground.
- [ ] Owner-field scan (D10): every item on the board or register carries an owner resolving to a current role key; unassigned items and legacy owner strings are findings. Evidence: scan output over the board or register.

## Manager, round close

- [ ] Round substance: decision delta summed across the round's items; a zero-delta round is flagged, not closed clean (F4).
- [ ] Blocked aging: every blocked item carries its cited basis and age; blocked items past the declared bound are escalated in the round record (F6).
- [ ] Operating cost computed for the round against the measure declared in loop config (F9).
- [ ] Per-slice exit reachability gate (T2-SLICE-01 / GOV-A12): run `python3 sim/dt_sim_validator.py --check-exit-reachability-dir data/slices` and confirm `status == PASS` across every slice JSON (0 unreachable slices). Evidence: command JSON output.
- [ ] Ending axis independence & EP-SLOT-01..06 gate (INTAKE-11-5): run `python3 tools/gate/check_ending_axis_independence.py` and confirm exit `0` (`status == OK`, 0 identical pairs, 0 core-disjoint overlaps, 0 precedence-masked endings, and structured JSON parity for `EP-SLOT-01..06` across `slice_06_act3_endings_matrix_r20.json` and `assets/constants.json`). Evidence: command JSON output.
- [ ] Foreshadowing-to-payoff ledger gate (INTAKE-12-5): run `python3 tools/gate/check_foreshadowing_payoff.py` against `assets/foreshadowing_payoff_ledger.json` and confirm exit `0` (`status == PASS`, 0 orphaned setups). Evidence: command JSON output.
- [ ] Environmental storytelling routine-plus-break gate (INTAKE-12-6): run `python3 tools/gate/check_env_storytelling.py` and confirm exit `0` (`status == PASS`, non-empty `env_routine` and `env_break` on every `data/slices/slice_*.json`). Evidence: command JSON output.

## Verifier, per round

- [ ] Verifier independence check: the verifier of each pass is not its producer, and the round's role assignments match the separation record (F5). Evidence: assignment record per pass.
- [ ] Coverage measure: the coverage grids stand populated, with every cell in the empty or thin state and their quality sums uncomputed, so the round's coverage reads on the derived yield-figure vector (per-pass and per-draw yield figures, the depth gate, grid movement, and the gain curve over rounds), with expansion read by calculated derivation and research by independent grading. Once quality sums stand computed by their named producer and cells reach the covered state, the grid audit applies: empty cells with no candidate and no draw event are aged; cells aging past the declared bound become findings (F8). Evidence: the yield-figure vector for the round, or grid audit output once quality sums stand computed.
- [ ] Falsification quota: the declared number of previously closed items re-probed this round, with outcomes recorded (applies to every judgment-class row and to closed-item sampling generally).
- [ ] Cross-lane entity parity bidirectional reconciliation (T1-ENTITY-01 / GOV-A03, judgment-covered): confirm entities named in canonical lane specs (`docs/lanes/*.md`) resolve cleanly against `docs/world/entity_uniqueness_ledger.json` (and vice versa, with zero orphaned, duplicated, or cross-lane colliding IDs); supplement with `python3 tools/gate/check_entity_uniqueness.py` for the uniqueness ledger leg (no standalone bidirectional detector added yet per CODE_FEATURE_PROPOSAL_GATE). Evidence: bidirectional reconciliation table or diff summary plus uniqueness-gate exit code.

## Founding and per-amendment

- [ ] ADR presence check: every founding decision named in the plan has an ADR in `docs/decisions/`, and every ADR's consequences cite their enforcing checks (D6). Evidence: ADR list against the decision list.
