# FRIR-NEW-03: Sentimental Keepsakes and Non-Functional Heirloom Item Class

Owner ticket: `FRIR-NEW-03` (4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Cross-references: `GEAR-HUMAN-01`, `assets/protagonist.json`, `docs/lanes/LANE-F-BESTIARY-ECOLOGY-ITEM-CATALOG.md`, `docs/lanes/LANE-H-CRAFTING-EXPERIMENTATION-RECIPES.md`.

## Orthogonal Axes and Exact Member Enums

- `keepsake_origin`: `DEPARTED_COMPANION`, `CHILDHOOD_VILLAGE`, `FAILED_EXPEDITION`, `MUNDANE_PROMISE_TOKEN`
- `functional_utility`: `ZERO_STAT_VALUE`, `COSMETIC_INSPECT_ONLY`, `MINOR_SENTIMENT_BUFF`, `UNLOCK_DIALOGUE_KEY`
- `preservation_condition`: `INTACT_KEPT`, `WEATHER_WORN`, `REPAIRED_PATCHWORK`, `LOST_UNRECOVERABLE`
- `pruning_anchor`: `NEVER_AUTO_SCRAP`, `MEMORY_PRUNE_PROTECTED`, `EXPLICIT_CONSENT_DROP`, `HEIRLOOM_PASSDOWN`

## Illegal-Combo Guardrails

- `ZERO_STAT_VALUE` cannot be converted into high-yield industrial salvage components.
- `LOST_UNRECOVERABLE` cannot emit `INTACT_KEPT` inspection text.
- Auto-scrap and encumbrance cleanup routines MUST honor `NEVER_AUTO_SCRAP` and `MEMORY_PRUNE_PROTECTED` flags; zero combat DPS fields are required on `ZERO_STAT_VALUE` items.

## Heirloom Protection and Callback Matrix (Anti-Collapse Baseline)

| `keepsake_origin` | Default `functional_utility` | `preservation_condition` | `pruning_anchor` | Inventory / Narrative Behavior |
| --- | --- | --- | --- | --- |
| `DEPARTED_COMPANION` | `UNLOCK_DIALOGUE_KEY` | `INTACT_KEPT` | `MEMORY_PRUNE_PROTECTED` | Gates quiet callback exchanges in late-game settlements |
| `CHILDHOOD_VILLAGE` | `ZERO_STAT_VALUE` | `WEATHER_WORN` | `NEVER_AUTO_SCRAP` | Skipped by auto-scrap; no DPS or industrial salvage yield |
| `FAILED_EXPEDITION` | `COSMETIC_INSPECT_ONLY` | `REPAIRED_PATCHWORK` | `EXPLICIT_CONSENT_DROP` | Requires explicit player confirmation before discard |
| `MUNDANE_PROMISE_TOKEN` | `MINOR_SENTIMENT_BUFF` | `INTACT_KEPT` | `HEIRLOOM_PASSDOWN` | Preserves provenance metadata across camp/act handoffs |
