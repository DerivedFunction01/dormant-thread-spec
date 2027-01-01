# FRIR-NEW-11: Material and Visual Storytelling of Grief and Delayed Realization

Owner ticket: `FRIR-NEW-11` (3-axis matrix: 4 x 4 x 3 = 48 states). Status: `implemented_unverified`.
Cross-references: `FRIR-NEW-02`, `FRIR-NEW-03`, `docs/narrative_bible/zone_vignettes.md`, `docs/lanes/LANE-K-NARRATIVE-BRANCHES-ENDINGS.md`, `tools/gate/check_emotional_moral_stakes.py`.

## Orthogonal Axes and Exact Member Enums

- `material_cue_layer`: `EMPTY_HABIT_SLOT`, `WORN_TOOL_GROOVE`, `UNSENT_LETTER_OR_TAG`, `FADED_SEASONAL_MARK`
- `realization_delay`: `IMMEDIATE_NUMB`, `NEXT_ARC_CALLBACK`, `DECADE_LATER_RETURN`, `POST_FINALE_EPILOGUE`
- `explicitness_guard`: `SUBTEXT_ONLY_PROP`, `SINGLE_QUIET_LINE`, `MUTUAL_SILENCE_BEAT`

## Illegal-Combo Guardrails

- `IMMEDIATE_NUMB` paired with `SUBTEXT_ONLY_PROP` cannot emit melodramatic multi-paragraph monologue flags.
- `POST_FINALE_EPILOGUE` cannot require active mid-Act-1 combat triggers to display.
- Every grief beat MUST bind a concrete `material_cue_layer`; flattening grief into explicit explanatory monologue violates the restraint guard.

## Material Cue and Delayed Realization Matrix (Anti-Collapse Baseline)

| `material_cue_layer` | Typical `realization_delay` | `explicitness_guard` | Beat Timing and Prop Rule |
| --- | --- | --- | --- |
| `EMPTY_HABIT_SLOT` | `IMMEDIATE_NUMB` | `SUBTEXT_ONLY_PROP` | Unused mug, chair, or tool peg left in place with zero exposition |
| `WORN_TOOL_GROOVE` | `NEXT_ARC_CALLBACK` | `SINGLE_QUIET_LINE` | Handle wear noticed during routine repair (`FRIR-NEW-10`) |
| `UNSENT_LETTER_OR_TAG` | `DECADE_LATER_RETURN` | `MUTUAL_SILENCE_BEAT` | Surfaced via heirloom/keepsake handoff (`FRIR-NEW-03`) |
| `FADED_SEASONAL_MARK` | `POST_FINALE_EPILOGUE` | `SUBTEXT_ONLY_PROP` | Weather-worn mark on a milestone or doorway; no combat trigger |
