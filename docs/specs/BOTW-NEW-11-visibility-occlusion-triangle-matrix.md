# BOTW-NEW-11: Dynamic Visibility-Radius Degradation and Landmark Occlusion-Triangle Graph

Owner ticket: `BOTW-NEW-11` (3-axis matrix: 4 x 3 x 4 = 48 states). Status: `implemented_unverified`.
Cross-references: `SITE-ARCH-01`, `assets/coverage/sites.json`, `docs/lanes/LANE-I-SITES-RUINS-CAMPS-TOWNS-ECOSYSTEMS.md`, `docs/narrative_bible/zone_vignettes.md`.

## Orthogonal Axes and Exact Member Enums

- `visibility_band`: `CLEAR_HORIZON`, `HAZE_MID`, `FOG_OR_STORM_SHORT`, `NEAR_BLIND_WHITEOUT`
- `vantage_elevation`: `VALLEY_FLOOR`, `RIDGE_PASS`, `TOWER_OVERLOOK`
- `landmark_pull_class`: `SILHOUETTE_TOWER`, `RISING_SMOKE_BEACON`, `GLOWING_MANA_SPIRE`, `LOCAL_SIGNPOST`

## Illegal-Combo Guardrails

- `NEAR_BLIND_WHITEOUT` cannot expose long-range unlit silhouettes across valley floors.
- `VALLEY_FLOOR` cannot claim unobstructed line-of-sight across occluding ridge triangles.
- `TOWER_OVERLOOK` MUST expose strictly more sightline edges than `VALLEY_FLOOR` under `CLEAR_HORIZON`.

## Visibility and Occlusion-Triangle Matrix (Anti-Collapse Baseline)

| `visibility_band` | `vantage_elevation` | `landmark_pull_class` | Sightline Edge Rule |
| --- | --- | --- | --- |
| `CLEAR_HORIZON` | `TOWER_OVERLOOK` | `SILHOUETTE_TOWER` | Maximum unoccluded horizon edge count |
| `HAZE_MID` | `RIDGE_PASS` | `RISING_SMOKE_BEACON` | Retains mid-range pull above ridge silhouette |
| `FOG_OR_STORM_SHORT` | `RIDGE_PASS` | `GLOWING_MANA_SPIRE` | Partial pull retained when `LOCAL_SIGNPOST` occludes |
| `NEAR_BLIND_WHITEOUT` | `VALLEY_FLOOR` | `SILHOUETTE_TOWER` | Valley silhouettes masked; zero long-range sightline |
