# FRIR-NEW-04: Mundane and Useless Folk-Magic Spells (Non-Combat Curiosity Catalog)

Owner ticket: `FRIR-NEW-04` (3-axis matrix: 4 x 4 x 4 = 64 states). Status: `implemented_unverified`.
Cross-references: `CAST-HUMAN-01`, `assets/coverage/rune_magic.json`, `docs/lanes/LANE-B-RUNE-MAGIC-SPEC.md`.

## Orthogonal Axes and Exact Member Enums

- `folk_magic_domain`: `DOMESTIC_CHORE`, `BOTANICAL_NOVELTY`, `SENSORY_TRICK`, `WEATHER_TRIFLE`
- `acquisition_channel`: `OLD_WOMAN_ERRAND`, `DUSTY_BOOKSTALL`, `APPRENTICE_TRADE`, `RUINED_COTTAGE_SCRAP`
- `emotional_resonance`: `QUIET_DELIGHT`, `NOSTALGIC_STING`, `SOCIAL_ICEBREAKER`, `LOCAL_CURIOSITY_PRIDE`

## Illegal-Combo Guardrails

- `DOMESTIC_CHORE` curiosities cannot bypass military combat armor or siege gates.
- `RUINED_COTTAGE_SCRAP` cannot grant top-tier guild archival certification spells.
- All 8 catalog entries carry `combat_creep: zero`, zero lethal damage formulas, and route discovery through quiet travel stops rather than boss loot tables.

## Folk Curiosity Catalog (8 Distinct Entries, `zero-combat-creep`)

| ID | Curiosity Name | `folk_magic_domain` | `acquisition_channel` | `emotional_resonance` | Tag |
| --- | --- | --- | --- | --- | --- |
| `FM-01` | Warm-Kettle Thumb | `DOMESTIC_CHORE` | `OLD_WOMAN_ERRAND` | `QUIET_DELIGHT` | `zero-combat-creep` |
| `FM-02` | Soot-Lift Sweep | `DOMESTIC_CHORE` | `RUINED_COTTAGE_SCRAP` | `NOSTALGIC_STING` | `zero-combat-creep` |
| `FM-03` | Blue-Frost Daisy | `BOTANICAL_NOVELTY` | `APPRENTICE_TRADE` | `LOCAL_CURIOSITY_PRIDE` | `zero-combat-creep` |
| `FM-04` | Mint-Leaf Refresh | `BOTANICAL_NOVELTY` | `OLD_WOMAN_ERRAND` | `SOCIAL_ICEBREAKER` | `zero-combat-creep` |
| `FM-05` | Sweet-Turnip Scent | `SENSORY_TRICK` | `DUSTY_BOOKSTALL` | `QUIET_DELIGHT` | `zero-combat-creep` |
| `FM-06` | Chalk-Chime Whisper | `SENSORY_TRICK` | `APPRENTICE_TRADE` | `SOCIAL_ICEBREAKER` | `zero-combat-creep` |
| `FM-07` | Umbrella-Dry Breeze | `WEATHER_TRIFLE` | `DUSTY_BOOKSTALL` | `NOSTALGIC_STING` | `zero-combat-creep` |
| `FM-08` | Sunbeam-Tile Tilt | `WEATHER_TRIFLE` | `RUINED_COTTAGE_SCRAP` | `LOCAL_CURIOSITY_PRIDE` | `zero-combat-creep` |
