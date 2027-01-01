# DT-ENUM-CULTURE-01: Act 1 Pre-First-Contact Culture Discovery (4-Axis Matrix)

Owner ticket: `DT-ENUM-CULTURE-01` (4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Linked existing tickets (no duplication): `SUBN-NEW-09` (voice-log forensics), `MUSH-NEW-03` (language/literacy comprehension), `BOTW-NEW-07` (multi-solution rune/puzzle grammar), `GAP-FRIR-11` (quiet decompression beats and Act 1 bipedal integrity).
Cross-references: `docs/narrative_bible/discovery_pacing_curve.md`, `docs/lanes/LANE-K-NARRATIVE-BRANCHES-ENDINGS.md` Sec 38.8, `docs/lanes/LANE-I-SITES-RUINS-CAMPS-TOWNS-ECOSYSTEMS.md` Sec 37, `docs/lanes/LANE-L-FIRST-CONTACT-SEEDBANK-CULTURE.md` (`comm_stage == 0`), `assets/epistemic_conflicts_ledger.json`, `docs/decisions/ADR-002-protagonist-body.md`.

## Scope and Invariants

- Strictly Act 1 zero-sapient framing (`act_2_boundary_crossed == false`): the player learns local and predecessor culture exclusively through inanimate traces, abandoned ruins, physical wear patterns, archived logs, and passive signals prior to First Contact.
- Zero runtime LLM APIs: every hypothesis tag, idiom unlock, confidence transition, and misattribution penalty resolves deterministically from state enums, site visitation booleans, and corroboration counts.
- Zero visual/audio asset scope: pure text, schematic token IDs, and headless state records.

## Orthogonal Axes and Exact Member Enums

- `discovery_channel`: `NON_TELEOLOGICAL_RELIC`, `ARCHIVAL_CACHE_LOG`, `DECODED_SIGNAL_BEACON`, `INDIRECT_CAST_TRACE`
- `comprehension_tier`: `UNSEEN`, `PROVISIONAL_HYPOTHESIS`, `CROSS_VERIFIED`, `CONFIRMED_IDIOM`
- `trace_age_band`: `FRESH_PRE_CROSSING`, `RECENT_Y0_5`, `MID_Y5_15`, `COLLAPSE_Y15_35`
- `epistemic_confidence`: `LOW_AMBIGUOUS`, `MEDIUM_BIASED`, `HIGH_CONVERGENT`, `CONTRADICTORY_DISPUTED`

Cartesian product: 4 x 4 x 4 x 4 = 256 discrete culture-discovery states.

## Cross-Lane `LOG-Z1-A..Z3-B` Anchor Conflict Record

Audit of live `b3de39d` confirms a real site-anchor conflict between `docs/narrative_bible/discovery_pacing_curve.md` (GAP-SUBN-07 table, lines 35 to 40) and the paired `LANE-K` Sec 38.8 (lines 2591 to 2596) + `LANE-I` Sec 37 (lines 1367 to 1372) reconciliation tables. Frozen/cooldown-locked lanes are NOT silently mutated by this spec; the conflict is recorded verbatim below with a proposed canonical reconciliation rule for a future ruling ADR.

| Log ID | `discovery_pacing_curve.md` Anchor | `LANE-K` Sec 38.8 / `LANE-I` Sec 37 Anchor | Conflict Status | Proposed Canonical Rule |
| --- | --- | --- | --- | --- |
| `LOG-Z1-A` | `ZONE_1_APPROACH` (`CAMP-01`) | `RUIN-02` (Zone 2, Era A, `Y-35 to Y-24`) | `MISMATCH_SITE_AND_ZONE` | Adopt `LANE-I` / `LANE-K` anchor (`RUIN-02`) as SSOT |
| `LOG-Z1-B` | `ZONE_1_APPROACH` (`RUIN-01`) | `CAMP-01` (Zone 1-2 corridor, Era B, `Y-24 to Y-14`) | `MISMATCH_SITE_AND_ERA` | Adopt `LANE-I` / `LANE-K` anchor (`CAMP-01`) as SSOT |
| `LOG-Z2-A` | `ZONE_2` (`RUIN-02`) | `RUIN-05` (Zone 4, Era B, `Y-24 to Y-14`) | `MISMATCH_SITE_AND_ZONE` | Adopt `LANE-I` / `LANE-K` anchor (`RUIN-05`) as SSOT |
| `LOG-Z2-B` | `ZONE_2` (`CAMP-02`) | `CAMP-04` (Zone 1 Early, Era C, `Y-14 to Y-9`) | `MISMATCH_SITE_AND_ZONE` | Adopt `LANE-I` / `LANE-K` anchor (`CAMP-04`) as SSOT |
| `LOG-Z3-A` | `ZONE_3` (`RUIN-03`) | `RUIN-07` (Zone 3 Late, Era A, `Y-35 to Y-24`) | `MISMATCH_SITE_ONLY` | Adopt `LANE-I` / `LANE-K` anchor (`RUIN-07`) as SSOT |
| `LOG-Z3-B` | `ZONE_3` (`CAMP-03`) | `CAMP-06` (Zone 2-3 scree, Era C, `Y-14 to Y-9`) | `MISMATCH_SITE_AND_ZONE` | Adopt `LANE-I` / `LANE-K` anchor (`CAMP-06`) as SSOT |

Proposed canonical reconciliation rule (no silent edit to frozen lanes):
1. Designate `LANE-I` Sec 37 site anchors paired with `LANE-K` Sec 38.8 verbatim archive entries as the single canonical owner once cooldown lifts.
2. Convert `discovery_pacing_curve.md` Sec 1 (`LOG-Z1-A..Z3-B`) into a read-only reference view citing `[[ref:docs/lanes/LANE-I-SITES-RUINS-CAMPS-TOWNS-ECOSYSTEMS.md#section_37]]` so pacing rhythm rules (`DPC-01..04`) remain decoupled from duplicate site coordinates.
3. Preserve all `SUBN-NEW-09` forensic metadata fields (`signal_integrity`, `clock_alignment`, `authenticity_state`, `verification_step`) as orthogonal attachments on each `ARCHIVAL_CACHE_LOG` and `DECODED_SIGNAL_BEACON` record.

## Illegal-Combo Guardrails

- `UNSEEN` cannot pair with `HIGH_CONVERGENT` or `CONTRADICTORY_DISPUTED`; zero-observation records remain strictly `LOW_AMBIGUOUS`.
- `NON_TELEOLOGICAL_RELIC` alone (without a second distinct `discovery_channel`) cannot promote `comprehension_tier` directly to `CONFIRMED_IDIOM` (blocks instant cultural decoding from a single broken pot or tool).
- `FRESH_PRE_CROSSING` paired with `INDIRECT_CAST_TRACE` in Act 1 cannot represent live direct human presence; it is restricted to unmanned traces (ash, wheel ruts, dropped cloth, marker cairn wedges) preserving `act_2_boundary_crossed == false`.
- `COLLAPSE_Y15_35` paired with `DECODED_SIGNAL_BEACON` cannot carry `HIGH_CONVERGENT` unless `SUBN-NEW-09` `clock_alignment` is resolved past `EPOCH_RESET_SKEW`.
- `CONFIRMED_IDIOM` cannot remain valid while `epistemic_confidence == CONTRADICTORY_DISPUTED` without opening an epistemic conflict flag in `assets/epistemic_conflicts_ledger.json`.

## Anti-Collapse Baseline Table (8 Representative States)

| Row | `discovery_channel` | `comprehension_tier` | `trace_age_band` | `epistemic_confidence` | Deterministic Field Outcome |
| --- | --- | --- | --- | --- | --- |
| 1 | `NON_TELEOLOGICAL_RELIC` | `UNSEEN` | `COLLAPSE_Y15_35` | `LOW_AMBIGUOUS` | Cataloged as inert slag or weathered masonry; no cultural tag promoted |
| 2 | `NON_TELEOLOGICAL_RELIC` | `PROVISIONAL_HYPOTHESIS` | `MID_Y5_15` | `MEDIUM_BIASED` | Emits tentative `HYP_SALVAGE_DEBRIS` tag pending cross-site match |
| 3 | `ARCHIVAL_CACHE_LOG` | `PROVISIONAL_HYPOTHESIS` | `COLLAPSE_Y15_35` | `MEDIUM_BIASED` | Records single-voice entry (`LOG-Z1-A..Z3-B`) with unverified era bias |
| 4 | `ARCHIVAL_CACHE_LOG` | `CROSS_VERIFIED` | `MID_Y5_15` | `HIGH_CONVERGENT` | Corroborates tool tolerance and ration habits across two distinct sites |
| 5 | `DECODED_SIGNAL_BEACON` | `PROVISIONAL_HYPOTHESIS` | `RECENT_Y0_5` | `CONTRADICTORY_DISPUTED` | Flags epoch-skew echo against `SUBN-NEW-09`; opens forensic discrepancy |
| 6 | `DECODED_SIGNAL_BEACON` | `CROSS_VERIFIED` | `RECENT_Y0_5` | `HIGH_CONVERGENT` | Confirms periodic maintenance cadence without revealing sapient identity |
| 7 | `INDIRECT_CAST_TRACE` | `PROVISIONAL_HYPOTHESIS` | `FRESH_PRE_CROSSING` | `LOW_AMBIGUOUS` | Logs cold hearth ash and fresh cart ruts; triggers boundary vigilance only |
| 8 | `INDIRECT_CAST_TRACE` | `CONFIRMED_IDIOM` | `RECENT_Y0_5` | `HIGH_CONVERGENT` | Unlocks deterministic First Contact etiquette modifier (requires prior `CROSS_VERIFIED` relic or log link) |

## Explicit Schema Contract

```json
{
  "schema_id": "dormant_thread.dt_enum_culture_01.v1",
  "entry_id": "string (unique cultural trace token)",
  "source_log_ref": "optional string (LOG-Z1-A..Z3-B or null)",
  "site_anchor_id": "string (LANE-I RUIN-* or CAMP-*)",
  "discovery_channel": "NON_TELEOLOGICAL_RELIC | ARCHIVAL_CACHE_LOG | DECODED_SIGNAL_BEACON | INDIRECT_CAST_TRACE",
  "comprehension_tier": "UNSEEN | PROVISIONAL_HYPOTHESIS | CROSS_VERIFIED | CONFIRMED_IDIOM",
  "trace_age_band": "FRESH_PRE_CROSSING | RECENT_Y0_5 | MID_Y5_15 | COLLAPSE_Y15_35",
  "epistemic_confidence": "LOW_AMBIGUOUS | MEDIUM_BIASED | HIGH_CONVERGENT | CONTRADICTORY_DISPUTED",
  "corroborating_entry_ids": "array<string> (>=2 required for CONFIRMED_IDIOM)",
  "subn_new_09_forensic_ref": "optional object {signal_integrity, clock_alignment, authenticity_state, verification_step}",
  "act_2_boundary_crossed": "boolean (must be false for Act 1 discovery records)",
  "mush_new_03_lexicon_seed": "optional string (bridges into Act 2 FluencyBand)"
}
```

## Acceptance Criteria and Pre-Code Checks

1. `AC-CULT-01`: All 4 orthogonal axes preserve exact 4-member closed enums yielding 256 theoretical states, with illegal-combo guardrails enforced at schema validation.
2. `AC-CULT-02`: `LOG-Z1-A..Z3-B` anchor conflict between `discovery_pacing_curve.md` and `LANE-K` Sec 38.8 / `LANE-I` Sec 37 is explicitly tracked with zero silent mutation of cooldown-locked lanes.
3. `AC-CULT-03`: Every `CONFIRMED_IDIOM` state links to at least 2 distinct `discovery_channel` records or verified cross-site corroborations.
4. `AC-CULT-04`: Zero Act 1 records violate `act_2_boundary_crossed == false`; `INDIRECT_CAST_TRACE` entries remain strictly inanimate.
5. `PC-CULT-01`: Pre-code validator asserts `UNSEEN` implies `LOW_AMBIGUOUS` and rejects `COLLAPSE_Y15_35` + `DECODED_SIGNAL_BEACON` + `HIGH_CONVERGENT` when `SUBN-NEW-09` `clock_alignment == EPOCH_RESET_SKEW`.
6. `PC-CULT-02`: Zero banned separators (`U+2014`, `U+2013`, `U+00B7`) and zero runtime LLM API references.
