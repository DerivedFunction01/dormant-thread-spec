# FRIR-NEW-01: Generational Memory Decay and Changing Landmark Registry

Owner ticket: `FRIR-NEW-01` (4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Cross-references: `TRACE-DECAY-01`, `assets/coverage/sites.json`, `docs/narrative_bible/zone_vignettes.md`, `docs/lanes/LANE-I-SITES-RUINS-CAMPS-TOWNS-ECOSYSTEMS.md`.

## Orthogonal Axes and Exact Member Enums

- `time_since_founding_band`: `YEARS_1_TO_20`, `GENERATIONS_20_TO_80`, `CENTURY_80_TO_300`, `EPOCH_300_PLUS`
- `landmark_mutation_class`: `INTACT_ORIGINAL`, `REBUILT_MISLABELED`, `RUIN_REUSED_FOUNDATION`, `ERASED_TO_TOPONYM`
- `oral_fidelity_band`: `EYE_WITNESS_LIVING`, `SECOND_HAND_FAMILY`, `FOLK_BALLAD_DRIFT`, `MYTHIC_INVERSION`
- `corroboration_trace`: `ENGRAVED_DATE_STONE`, `ARCHIVE_DEED_COPY`, `STRATIGRAPHY_ONLY`, `ZERO_PHYSICAL_REMAINS`

## Illegal-Combo Guardrails

- `YEARS_1_TO_20` cannot emit `EPOCH_300_PLUS` mythic inversion without a prior catastrophic erasure event.
- `ZERO_PHYSICAL_REMAINS` cannot verify `ENGRAVED_DATE_STONE` alignment.
- `ERASED_TO_TOPONYM` cannot carry intact original structural affordances.

## Generational Decay Progression Table (Anti-Collapse Baseline)

| `time_since_founding_band` | Default `landmark_mutation_class` | Default `oral_fidelity_band` | Primary `corroboration_trace` | Field Clue Behavior |
| --- | --- | --- | --- | --- |
| `YEARS_1_TO_20` | `INTACT_ORIGINAL` | `EYE_WITNESS_LIVING` | `ENGRAVED_DATE_STONE` | Direct founder names and functional geometry preserved |
| `GENERATIONS_20_TO_80` | `REBUILT_MISLABELED` | `SECOND_HAND_FAMILY` | `ARCHIVE_DEED_COPY` | Minor plaque rename contradicts surviving deed copy |
| `CENTURY_80_TO_300` | `RUIN_REUSED_FOUNDATION` | `FOLK_BALLAD_DRIFT` | `STRATIGRAPHY_ONLY` | Ballad reverses cause; footing stone proves older era |
| `EPOCH_300_PLUS` | `ERASED_TO_TOPONYM` | `MYTHIC_INVERSION` | `ZERO_PHYSICAL_REMAINS` | Place-name survives only as local legend or map label |
