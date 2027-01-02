# INTAKE-11-10: PROP-CHK-09 Quantitative Elapsed-History Span, Unique Asset, and Competing-Ideology Book Floors

Status: implemented_unverified
Owner: world_merger
Source: 11-SEED-X-CHECKLIST-CHALLENGE-2026-12-26.md

## 1. Quantitative Elapsed-History Span Checks (RUIN-01..09)

Every ruin site record RUIN-01 through RUIN-09 must declare integer bounds and a discrete decay tier:
- elapsed_years_min >= 0 and elapsed_years_max >= elapsed_years_min
- At least 3 distinct decay eras across RUIN-01..09: recent (0..49 yrs), weathered (50..249 yrs), ancient (250..1200 yrs)
- Material weathering tags must agree with the declared decay tier (fresh_weld forbidden on ancient; structural_collapse required on ancient sites unless sealed_vault=true)

## 2. Per-Location Unique Asset Audit Floors

To prevent asset cloning across distinct locations:
- Each named ruin location RUIN-01..09 requires unique_asset_count_min >= 3 bespoke landmark props or silhouette anchors not shared with any other ruin site
- Shared modular kit pieces may not exceed reused_mesh_ratio_max <= 0.45 of a site's visible prop budget
- Each site audit record records site_id, total_props, unique_props, reused_mesh_ratio, and pass_flag

## 3. Competing-Ideology Book Coverage Floors

To prevent single-voice lore flattening inside discoverable texts:
- World lore shelves must represent at least ideology_axis_count >= 3 distinct competing factions or philosophies
- Each represented ideology requires books_per_ideology_min >= 2 primary texts authored from inside that viewpoint
- Every ideology axis requires mutual_contradiction_links_min >= 1 explicit factual or interpretive disagreement cross-linked to an opposing text ID

## 4. Validator Contract and Fail-Closed Rules

- Fail closed on missing elapsed_years_min/max, negative spans, duplicate unique asset IDs across two ruin sites, or any ideology with fewer than 2 texts.
- Reconcile counts deterministically during PROP-CHK-09 passes with zero silent rounding or ungrounded fallbacks.
