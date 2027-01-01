# DT-ENUM-FC-PASS-01: First Contact Timing and Humanoid-Passing / Robot-Reveal (4-Axis Matrix)

Owner ticket: `DT-ENUM-FC-PASS-01` (4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Linked existing tickets (no duplication): `GAP-FRIR-11` (First Contact crossing and quiet decompression beats), `MUSH-NEW-03` (language/literacy gates at contact), `BOTW-NEW-07` (multi-solution bypasses for checkpoints/locks).
Cross-references: `docs/decisions/ADR-002-protagonist-body.md` (bipedal humanoid Prime Body, mana-inert at minute zero, armored knight silhouette progression), `docs/lanes/LANE-J-COMBAT-STEALTH-DETECTION.md` (Acoustic/RF/Thermal/Optical propagation channels), `docs/lanes/LANE-L-FIRST-CONTACT-SEEDBANK-CULTURE.md` (`fc_return_state`, `fc_readiness_delay_days`, `T0..T3` leak rates), `docs/lanes/LANE-E-HUMAN-PERSONAS-FACTIONS.md` (starting stances, legal_status).

## Scope and Invariants

- Bridges `ADR-002` bipedal humanoid Prime Body morphology directly to observable passing/reveal mechanics during First Contact and Act 2+ settlement entry.
- Zero protagonist pause privilege: `arrival_timing_band` evaluates against the shared living-world tick clock (`fc_readiness_delay_days` from `LANE-L` Sec 6).
- Zero runtime LLM APIs: scrutiny checks, emission thresholds, cover-blow triggers, and standoff transitions execute strictly via deterministic state enums and `LANE-J` propagation equations.

## Orthogonal Axes and Exact Member Enums

- `arrival_timing_band`: `TOO_EARLY_UNPREPPED`, `FAST_NOMINAL`, `BALANCED_NOMINAL`, `TOO_LATE_DEGRADED`
- `disguise_shell_state`: `EXPOSED_CHASSIS`, `PARTIAL_CLOAK_MASK`, `ARMORED_KNIGHT_SILHOUETTE`, `HIGH_FIDELITY_BEHAVIORAL_COVER`
- `observer_scrutiny_tier`: `INATTENTIVE_PASSERBY`, `CAUTIOUS_WATCH_GUARD`, `TECH_RUNE_INSPECTOR`, `FACTION_HOSTILE_HUNTER`
- `reveal_consequence_state`: `PASSING_UNNOTICED`, `SUSPICIOUS_PROBING`, `COVER_BLOWN_STANDOFF`, `EXPOSED_DETAIN_OR_DEAL`

Cartesian product: 4 x 4 x 4 x 4 = 256 discrete timing-and-passing states.

## Cross-Lane Bridges (`ADR-002`, `LANE-J`, `LANE-L`, `LANE-E`)

### 1. `LANE-J` Emission-to-Detection Propagation Channels

Each `disguise_shell_state` interacts with `observer_scrutiny_tier` across the four deterministic `LANE-J` channels:
- **Acoustic (`dB SPL`, `LANE-J` Sec 2.1):** Unshielded servo whine exposes `EXPOSED_CHASSIS` inside quiet watch perimeters; padding and armored gauntlets attenuate footstep signature while Festival noise (`Conduit-Flush Festival`, `LANE-E` Sec 1.6) raises masking floor.
- **RF (`2.4 GHz`, `dBm`, `LANE-J` Sec 2.2):** Active Pod telemetry or relay bursts (`+20 dBm`) bypass visual cover (`ARMORED_KNIGHT_SILHOUETTE`) when detected by specialized `TECH_RUNE_INSPECTOR` flux/EMI probes.
- **Thermal (`delta-T`, `LANE-J` Sec 2.3):** Cold-frame ambient match mimics unheated armor at dusk, whereas post-burst `I^2R` thermal throttling (e.g., `8.01 to 14.0 kg` overload in `LANE-L` Sec 15) creates anomalous exhaust plumes.
- **Optical / LOS (`LANE-J` Sec 2.5):** Evaluates `ADR-002` bipedal silhouette fidelity. Only `ARMORED_KNIGHT_SILHOUETTE` and `HIGH_FIDELITY_BEHAVIORAL_COVER` hold optical parity against `CAUTIOUS_WATCH_GUARD` in daylight.

### 2. `LANE-L` `fc_return_state` and Disclosure Tier (`T0..T3`) Mapping

- `TOO_EARLY_UNPREPPED` (low `fc_readiness_delay_days`, incomplete cover or lexicon): biases contact toward `MISUNDERSTOOD_HOSTILE` or `UNNOTICED_NEVER_MISSED` (`comm_stage == 0`), holding disclosure at `T0_FOLK_ZERO_REVEAL` (`+0.01/d` leak).
- `FAST_NOMINAL` (~6 d archetype, `LANE-L` Sec 6): opens `T1_BLACK_BOX_SWAPPER` (`+0.05/d`) trade swaps with minimal `fc_imprint_ratio` (`0.00 to 0.08`).
- `BALANCED_NOMINAL` (~53 d archetype, `LANE-L` Sec 6): unlocks `T2_INITIATED_PARTNER` (`+0.15/d`) negotiations, matching `fc_imprint_ratio` (~`0.33`) and `fc_world_fog_level` (~`0.39`).
- `TOO_LATE_DEGRADED` (`fc_readiness_delay_days >= 45` worsening shift or ~145 d High-Delay archetype): routes into `PRESUMED_DEAD_RETURN` (`N-FC-06->07->08`) or `TOO_LATE_SOLO` (`N-FC-09->10`, `fc_world_fog_level = 0.85`).
- `T3_FULL_INSIDER` (`+0.40/d` leak) is NEVER triggered passively by `COVER_BLOWN_STANDOFF`; per `LANE-L` Sec 20 it requires an explicit player disclosure flag inside an `EXPOSED_DETAIN_OR_DEAL` resolution.

## Owner / Prose Reconciliation Note: Premature "Iron Outsider" Label in `LANE-E`

Audit of live `b3de39d` flags `6` premature occurrences of `"Iron Outsider"` in `docs/lanes/LANE-E-HUMAN-PERSONAS-FACTIONS.md` (lines `49`, `90`, `96`, `102`, `175`, `287`):
- `LANE-E:49` defines `starting_stance` directly `"on the Iron Outsider"` before disclosure tier checks occur.
- `LANE-E:90`, `96`, `102` assign polity starting views (`REGION_GUILD_CITY`, `REGION_ACADEMY_ENCLAVE`, `REGION_FRONTIER_HAMLETS`) assuming observers already recognize a mechanical construct.
- `LANE-E:175` and `287` embed `"Iron Outsider"` inside persona `Starting Stance` fields before `T1..T3` exposure is resolved.

**Required owner/prose reconciliation (not silently mutated here):** When `LANE-E` cooldown permits, replace unconditional `"Iron Outsider"` starting labels with conditional cover-aware framing: observers react to an `UNKNOWN_WAYFARER` / `UNREGISTERED_STRANGER` while `reveal_consequence_state` is `PASSING_UNNOTICED` or `SUSPICIOUS_PROBING` (`T0_FOLK_ZERO_REVEAL`), and shift to `"Iron Outsider"` / `UNREGISTERED_CONSTRUCT` only after `COVER_BLOWN_STANDOFF` or explicit `EXPOSED_DETAIN_OR_DEAL` (`T1..T3`).

## First Contact Entourage Profile (`entourage_profile` Cross-Axis Multiplier)

Explicit cross-axis modifier linking `DT-ENUM-SUMMON-01` construct deployments to First Contact stance, faction suspicion, threat assessment, and humanoid-cover scrutiny:

| `entourage_profile` | Cover Scrutiny Multiplier | Starting Stance Shift | Threat & Faction Assessment | Humanoid-Cover Note |
| --- | --- | --- | --- | --- |
| `SOLO_EMPTY_HANDED` | `1.00x` | Baseline (`CAUTIOUS` / `SUSPICIOUS` per cover) | Minimal weaponized threat signal | Cleanest `ARMORED_KNIGHT_SILHOUETTE` or `HIGH_FIDELITY_BEHAVIORAL_COVER` pass |
| `ELECTRONIC_DRONES_ONLY` | `1.45x` | `-1` trust step on `TECH_RUNE_INSPECTOR` | Unfamiliar alien RF/rotorcraft flagged as espionage/precursor tech | Breaks low-profile cover quickly in daylight watch zones |
| `GOLEM_ONLY` | `1.20x` (`utility`) to `2.10x` (`combat`) | Guild curiosity vs. guard alert | Recognized as rune-forged construct craft; heavy combat frames trigger cordon checks | Triggers `GUILD_METAL` / `ACADEMY_ENCLAVE` scrutiny without alien RF leak |
| `MIXED_DRONE_AND_GOLEM` | `2.40x` to `3.00x` (cap) | Escalates directly to `SUSPICIOUS_PROBING` or `COVER_BLOWN_STANDOFF` | Dual anomaly (alien electronics + sovereign rune construct) maximizes threat score | Virtually incompatible with `PASSING_UNNOTICED`; forces `T1..T2` negotiation or retreat |

### Observer Cultural-Familiarity & Misclassification Lens (`familiar_golem_misclassification`)

Medieval-era observers have **no concept of robots or electronic drones**, whereas **golems, summoners, and runesmiths exist within their cultural mental model**. Cover checks therefore separate *physical threat size* from *cultural unfamiliarity*:

| `entourage_profile` | `familiar_golem_misclassification` | Observer Cultural Reading | Panic / Escalation Effect |
| --- | --- | --- | --- |
| `GOLEM_ONLY` (with `ARMORED_KNIGHT_SILHOUETTE`) | `ECCENTRIC_ARTIFICER`, `SUMMONER_INITIATE`, or `RUIN_SCHOLAR` | Familiar mana-forged construct craft; fits existing guild/academy roles | Often **lowers alien panic** relative to exposed robotics, trading pure hostility for inspectable charter/guild scrutiny |
| `ELECTRONIC_DRONES_ONLY` / exposed robotics | `UNCLASSIFIED_ANOMALY` or `HERESY_OR_CURSE_ALARM` | Silent, mana-inert metal flyer/chassis has zero local mental model | Triggers **high unfamiliarity penalty** and `TECH_RUNE_INSPECTOR` escalation despite much smaller mass (`2 to 15 kg`) |
| `MIXED_DRONE_AND_GOLEM` | `CONTRADICTORY_HYBRID_PARADOX` | Familiar rune golem operating beside an incomprehensible mana-inert machine | **Sharpest contradiction and curiosity spike**; accelerates `SUSPICIOUS_PROBING` / `COVER_BLOWN_STANDOFF` |

## Illegal-Combo Guardrails

- `EXPOSED_CHASSIS` cannot resolve to `PASSING_UNNOTICED` against `CAUTIOUS_WATCH_GUARD`, `TECH_RUNE_INSPECTOR`, or `FACTION_HOSTILE_HUNTER` in daylight LOS.
- `HIGH_FIDELITY_BEHAVIORAL_COVER` cannot pair with `TOO_EARLY_UNPREPPED` (requires prior `MUSH-NEW-03` functional gestures/idiom or `DT-ENUM-CULTURE-01` verified etiquette).
- `PASSING_UNNOTICED` cannot passively set `LANE-L` disclosure tier to `T3_FULL_INSIDER` (explicit disclosure flag required).
- `FACTION_HOSTILE_HUNTER` cannot ignore an active `+20 dBm` RF burst inside `LANE-J` detection range while logging `PASSING_UNNOTICED`.
- `ADR-002` Prime Body morphology invariant: no `disguise_shell_state` may revert the protagonist silhouette to a non-humanoid quadruped frame.

## Anti-Collapse Baseline Table (8 Representative States)

| Row | `arrival_timing_band` | `disguise_shell_state` | `observer_scrutiny_tier` | `reveal_consequence_state` | `LANE-L` Tier / Posture Effect |
| --- | --- | --- | --- | --- | --- |
| 1 | `TOO_EARLY_UNPREPPED` | `EXPOSED_CHASSIS` | `FACTION_HOSTILE_HUNTER` | `COVER_BLOWN_STANDOFF` | `T0` broken to `MISUNDERSTOOD_HOSTILE`; immediate cordon check |
| 2 | `TOO_EARLY_UNPREPPED` | `PARTIAL_CLOAK_MASK` | `INATTENTIVE_PASSERBY` | `SUSPICIOUS_PROBING` | `T0` leak `+0.01/d`; local rumor counter ticks `+1` |
| 3 | `FAST_NOMINAL` | `PARTIAL_CLOAK_MASK` | `CAUTIOUS_WATCH_GUARD` | `SUSPICIOUS_PROBING` | Checkpoint inspection; `T1_BLACK_BOX_SWAPPER` viable if RF dark |
| 4 | `FAST_NOMINAL` | `ARMORED_KNIGHT_SILHOUETTE` | `INATTENTIVE_PASSERBY` | `PASSING_UNNOTICED` | Zero cover penalty; full daylight settlement traversal |
| 5 | `BALANCED_NOMINAL` | `ARMORED_KNIGHT_SILHOUETTE` | `CAUTIOUS_WATCH_GUARD` | `PASSING_UNNOTICED` | Passes gate silhouette check; `T1`/`T2` charter talks open |
| 6 | `BALANCED_NOMINAL` | `HIGH_FIDELITY_BEHAVIORAL_COVER` | `TECH_RUNE_INSPECTOR` | `SUSPICIOUS_PROBING` | Holds optical cover; fails only on active RF/thermal spike |
| 7 | `TOO_LATE_DEGRADED` | `ARMORED_KNIGHT_SILHOUETTE` | `TECH_RUNE_INSPECTOR` | `EXPOSED_DETAIN_OR_DEAL` | Triggers `PRESUMED_DEAD_RETURN` audit; deal required for `T2`/`T3` |
| 8 | `TOO_LATE_DEGRADED` | `HIGH_FIDELITY_BEHAVIORAL_COVER` | `FACTION_HOSTILE_HUNTER` | `EXPOSED_DETAIN_OR_DEAL` | Forced charter or detention under `fc_world_fog_level = 0.85` |

## Explicit Schema Contract

```json
{
  "schema_id": "dormant_thread.dt_enum_fc_pass_01.v1",
  "event_id": "string (First Contact or checkpoint evaluation ID)",
  "arrival_timing_band": "TOO_EARLY_UNPREPPED | FAST_NOMINAL | BALANCED_NOMINAL | TOO_LATE_DEGRADED",
  "disguise_shell_state": "EXPOSED_CHASSIS | PARTIAL_CLOAK_MASK | ARMORED_KNIGHT_SILHOUETTE | HIGH_FIDELITY_BEHAVIORAL_COVER",
  "observer_scrutiny_tier": "INATTENTIVE_PASSERBY | CAUTIOUS_WATCH_GUARD | TECH_RUNE_INSPECTOR | FACTION_HOSTILE_HUNTER",
  "reveal_consequence_state": "PASSING_UNNOTICED | SUSPICIOUS_PROBING | COVER_BLOWN_STANDOFF | EXPOSED_DETAIN_OR_DEAL",
  "lane_j_channel_flags": "{acoustic_exceeded: bool, rf_burst_detected: bool, thermal_spike: bool, optical_mismatch: bool}",
  "lane_l_fc_return_state": "enum from LANE-L Sec 4",
  "lane_l_disclosure_tier": "T0_FOLK_ZERO_REVEAL | T1_BLACK_BOX_SWAPPER | T2_INITIATED_PARTNER | T3_FULL_INSIDER",
  "explicit_disclosure_flag": "boolean (required true for T3_FULL_INSIDER)",
  "entourage_profile": "SOLO_EMPTY_HANDED | ELECTRONIC_DRONES_ONLY | GOLEM_ONLY | MIXED_DRONE_AND_GOLEM",
  "familiar_golem_misclassification": "NONE | ECCENTRIC_ARTIFICER | SUMMONER_INITIATE | RUIN_SCHOLAR | UNCLASSIFIED_ANOMALY | HERESY_OR_CURSE_ALARM | CONTRADICTORY_HYBRID_PARADOX",
  "companion_cover_multiplier": "float >= 1.0 (injected by DT-ENUM-SUMMON-01 when constructs accompany player)"
}
```

## Acceptance Criteria and Pre-Code Checks

1. `AC-FCPASS-01`: All 4 axes declare exact 4-member closed enums (256 states) with clean bridges to `ADR-002`, `LANE-J`, `LANE-L`, and `LANE-E`.
2. `AC-FCPASS-02`: Premature `"Iron Outsider"` labels across all 6 `LANE-E` lines (`49`, `90`, `96`, `102`, `175`, `287`) are explicitly documented for owner/prose reconciliation without mutating frozen lanes.
3. `AC-FCPASS-03`: `T3_FULL_INSIDER` strictly requires `explicit_disclosure_flag == true`.
4. `PC-FCPASS-01`: Validator rejects `EXPOSED_CHASSIS` + `PASSING_UNNOTICED` for any scrutiny tier above `INATTENTIVE_PASSERBY` under daylight LOS.
5. `PC-FCPASS-02`: Validator rejects `HIGH_FIDELITY_BEHAVIORAL_COVER` paired with `TOO_EARLY_UNPREPPED`.
6. `PC-FCPASS-03`: Zero banned separators (`U+2014`, `U+2013`, `U+00B7`) and zero runtime LLM API references.
