# FRIR-NEW-06: Spell-Era Drift, Obsolete Techniques and Modern Counter-Spells

Owner ticket: `FRIR-NEW-06` (4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Cross-references: `CAST-HUMAN-01`, `TECH-TREE-01`, `assets/coverage/rune_magic.json`, `docs/lanes/LANE-B-RUNE-MAGIC-SPEC.md`.

## Orthogonal Axes and Exact Member Enums

- `technique_era`: `ANCIENT_PRECURSOR`, `CLASSICAL_GUILD`, `TRANSITION_IMPROVISED`, `MODERN_STANDARD`
- `counter_adoption`: `UNCATEGORIZED_NOVEL`, `NICHE_SPECIALIST`, `STANDARD_ACADEMY_DRILL`, `OBSOLETE_SOLVED`
- `substrate_compatibility`: `DIRECT_DROP_IN`, `ADAPTER_REQUIRED`, `EFFICIENCY_PENALTY`, `INCOMPATIBLE_LEGACY`
- `bot_analysis_depth`: `BLACK_BOX_COPY`, `PARTIAL_DECOMPILE`, `FORMAL_INVARIANT_PROOF`, `SYNTHETIC_MODERN_PORT`

## Illegal-Combo Guardrails

- `OBSOLETE_SOLVED` cannot simultaneously carry `UNCATEGORIZED_NOVEL` status in the same academy cohort.
- `BLACK_BOX_COPY` cannot jump directly to `SYNTHETIC_MODERN_PORT` without intermediate `PARTIAL_DECOMPILE` and `FORMAL_INVARIANT_PROOF` steps.
- `FORMAL_INVARIANT_PROOF` is required to port `INCOMPATIBLE_LEGACY` techniques into bounded-Wh `SYNTHETIC_MODERN_PORT` variants.

## Spell-Era Drift and Counter Mitigation Matrix (Anti-Collapse Baseline)

| `technique_era` | Default `counter_adoption` | `substrate_compatibility` | Required `bot_analysis_depth` | Matchup / Cost Behavior |
| --- | --- | --- | --- | --- |
| `ANCIENT_PRECURSOR` | `UNCATEGORIZED_NOVEL` | `INCOMPATIBLE_LEGACY` | `FORMAL_INVARIANT_PROOF` | High novelty vs modern wards until formally proved |
| `CLASSICAL_GUILD` | `OBSOLETE_SOLVED` | `EFFICIENCY_PENALTY` | `PARTIAL_DECOMPILE` | Deterministic counter mitigation under `STANDARD_ACADEMY_DRILL` |
| `TRANSITION_IMPROVISED` | `NICHE_SPECIALIST` | `ADAPTER_REQUIRED` | `BLACK_BOX_COPY` | Unstable adapter overhead; field-specific edge only |
| `MODERN_STANDARD` | `STANDARD_ACADEMY_DRILL` | `DIRECT_DROP_IN` | `SYNTHETIC_MODERN_PORT` | Lowest Wh cost and baseline academy counter parity |
