# FRIR-NEW-08: Chest/Container Mimicry and Risky Curiosity Traps (Act 2+/3)

Owner ticket: `FRIR-NEW-08` (3-axis matrix: 4 x 4 x 4 = 64 states). Status: `implemented_unverified`.
Cross-references: `SITE-ARCH-01`, `assets/coverage/sites.json`, `docs/lanes/LANE-I-SITES-RUINS-CAMPS-TOWNS-ECOSYSTEMS.md`, `docs/lanes/LANE-F-BESTIARY-ECOLOGY-ITEM-CATALOG.md`.

## Orthogonal Axes and Exact Member Enums

- `mimic_disguise`: `RELIC_CHEST`, `ARCHIVE_STRONG_BOX`, `SUPPLY_CACHE_CRATE`, `SEALED_SHRINE_URN`
- `pre_trigger_cue`: `WEIGHT_MASS_MISMATCH`, `THERMAL_OR_MANA_HUM`, `DUST_PATTERN_ANOMALY`, `LOCK_MECHANISM_SLIP`
- `extraction_outcome`: `CLEAN_DISARM_LOOT`, `PARTIAL_ESCAPE_COST`, `TRAPPED_RESOURCE_LOSS`, `COMPANION_RESCUE_PULL`

## Illegal-Combo Guardrails

- `CLEAN_DISARM_LOOT` cannot trigger without either passing a `pre_trigger_cue` check or expending a disarm tool charge.
- Act 1 opening safe tutorial caches cannot be rigged with un-telegraphed lethal mimics.
- Zero-cue lethal mimic definitions are rejected by validation; every `mimic_disguise` binds to at least one physical `pre_trigger_cue`.

## Mimic Disguise and Extraction Outcome Matrix (Anti-Collapse Baseline)

| `mimic_disguise` | Required `pre_trigger_cue` | Inspection Verb | Default Unchecked `extraction_outcome` | Recovery / Cost |
| --- | --- | --- | --- | --- |
| `RELIC_CHEST` | `THERMAL_OR_MANA_HUM` | Mana/thermal ping | `COMPANION_RESCUE_PULL` | Comedic-tense extraction time cost |
| `ARCHIVE_STRONG_BOX` | `LOCK_MECHANISM_SLIP` | Tumbler probe | `PARTIAL_ESCAPE_COST` | Minor tool durability loss |
| `SUPPLY_CACHE_CRATE` | `WEIGHT_MASS_MISMATCH` | Mass weigh check | `TRAPPED_RESOURCE_LOSS` | Pack ration/durability penalty |
| `SEALED_SHRINE_URN` | `DUST_PATTERN_ANOMALY` | Dust/draft read | `CLEAN_DISARM_LOOT` | Disarm charge or cue pass required |
