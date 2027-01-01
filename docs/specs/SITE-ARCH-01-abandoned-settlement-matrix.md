# SITE-ARCH-01: Abandoned Settlement and Site Archetype Matrix (6-Axis)

Owner ticket: `SITE-ARCH-01` (6-axis matrix: 6 x 3 x 4 x 4 x 4 x 4 = 4608 structural configurations). Status: `implemented_unverified`.
Cross-references: `TRACE-DECAY-01`, `SALVAGE-ECON-01`, `docs/lanes/LANE-I-SITES-RUINS-CAMPS-TOWNS-ECOSYSTEMS.md`, `docs/lanes/LANE-C-WORLD-MOBS-ECONOMY-SPECS.md`, `assets/zones.jsonl`.

## Orthogonal Axes and Exact Member Enums

- `site_archetype`: `MINE_TUNNEL`, `MARKET`, `PORT`, `LARGE_CITY`, `POOR_VILLAGE`, `HYBRID_SITE`
- `site_series_origin`: `RUIN_01_09_PREDECESSOR`, `CAMP_01_07_TRANSIENT`, `SETTLEMENT_ACTIVE_TRANSITION`
- `mana_clue_class`: `CHALK_RESIDUE_LEDGER`, `DEPLETED_CRYSTAL_SEAM`, `SCORCHED_WARD_PYLON`, `SILENT_RELAY_MANIFOLD`
- `hazard_profile`: `STRUCTURAL_COLLAPSE`, `THERMAL_OR_FLOOD`, `FAUNA_INFESTATION`, `RESIDUAL_EM_ARC`
- `salvage_tier`: `LOW_COMMON_SCRAP`, `MEDIUM_REFINED_STOCK`, `HIGH_PRECURSOR_CORE`, `EXHAUSTED_EMPTY`
- `elapsed_decay_state`: `FRESH_ABANDONED`, `WEATHERED_MONTHS`, `STRIPPED_YEARS`, `RECLAIMED_OVERGROWN`

## Illegal-Combo Guardrails

- `EXHAUSTED_EMPTY` salvage_tier cannot emit `HIGH_PRECURSOR_CORE` loot without a documented hidden-cache trigger.
- `FRESH_ABANDONED` cannot combine with `RECLAIMED_OVERGROWN` flora density.
- `PORT` archetype must specify a water, brine, or flood hazard edge rather than generic dry-town phrasing.

## Archetype Distinctness Matrix (Anti-Collapse Baseline)

| `site_archetype` | Primary `mana_clue_class` | Primary `hazard_profile` | Default `salvage_tier` (Baseline kg) | Mapped Series Examples |
| --- | --- | --- | --- | --- |
| `MINE_TUNNEL` | `DEPLETED_CRYSTAL_SEAM` | `STRUCTURAL_COLLAPSE` | `MEDIUM_REFINED_STOCK` (`18.0 kg`) | `RUIN-01`, `RUIN-04` |
| `MARKET` | `CHALK_RESIDUE_LEDGER` | `FAUNA_INFESTATION` | `LOW_COMMON_SCRAP` (`9.5 kg`) | `CAMP-02`, `CAMP-05` |
| `PORT` | `SCORCHED_WARD_PYLON` | `THERMAL_OR_FLOOD` (brine surge) | `MEDIUM_REFINED_STOCK` (`14.2 kg`) | `RUIN-06`, `CAMP-03` |
| `LARGE_CITY` | `SILENT_RELAY_MANIFOLD` | `RESIDUAL_EM_ARC` | `HIGH_PRECURSOR_CORE` (`26.4 kg`) | `RUIN-08`, `RUIN-09` |
| `POOR_VILLAGE` | `CHALK_RESIDUE_LEDGER` | `STRUCTURAL_COLLAPSE` | `EXHAUSTED_EMPTY` (`2.1 kg`) | `CAMP-01`, `CAMP-06` |
| `HYBRID_SITE` | `SILENT_RELAY_MANIFOLD` | `RESIDUAL_EM_ARC` | `HIGH_PRECURSOR_CORE` (`21.8 kg`) | `RUIN-02`, `CAMP-07` |
