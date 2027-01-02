# NOISE-SIG-01: Shared EM/Acoustic/Mana Detection Signature Ecology

Owner ticket: `NOISE-SIG-01` (P2, non_blocking, 4-axis matrix: 5 x 4 x 4 x 5 = 400 emitter-receiver-terrain couplings). Status: `implemented_unverified`.
Dependencies: `MANA-ECON-01`.
Anchors: `docs/lanes/LANE-J-COMBAT-STEALTH-DETECTION.md:203-208`, `docs/lanes/LANE-B-RUNE-MAGIC-SPEC.md`, `docs/lanes/LANE-F-BESTIARY-ECOLOGY-ITEM-CATALOG.md`.

## Orthogonal Axes and Exact Member Enums

- `emitter_source`: `PLAYER_MANA_PACK_MOUNT`, `RELAY_TX_BURST`, `GUILD_ACTIVE_WARD`, `HUMAN_CAST_CYCLE`, `BOT_LOCOMOTION_MOTOR`
- `signal_channel`: `EM_RF_FIELD`, `ACOUSTIC_DB`, `MANA_FLUX_GRADIENT`, `THERMAL_IR_PLUME`
- `terrain_attenuation`: `OPEN_RIDGE_LOW_LOSS`, `BASIN_ECHO_REVERB`, `SHIELDED_VAULT_HIGH_LOSS`, `STORM_NOISE_MASKING`
- `receiver_class`: `FAUNA_B02_STAG`, `FAUNA_B05_COPPER_MITE`, `FAUNA_B09_REF_TRACKER`, `FAUNA_B25_NULL_MOTH`, `ACT2_FACTION_PATROL`

Cardinality check: 5 x 4 x 4 x 5 = 400 addressable emitter-receiver-terrain couplings.

## Unified Detection Field Schema

Every active emitter projects into one shared numeric detection field expressed in consistent physical units (prose references canonical lane budgets owned by `LANE-J`, `LANE-B`, and `LANE-F` rather than duplicating constants):

- `emitter_source`: enum member from `emitter_source`
- `signal_channel`: enum member from `signal_channel`
- `raw_em_w`: float >= 0 (active RF emission power in W; `0.0` for Passive RX Idle Watch at 2.0 W continuous per `LANE-J:207`)
- `raw_acoustic_db`: float >= 0 (source sound pressure level in dB at 1 m reference)
- `raw_mana_flux`: float >= 0 (MF/m^3 proxy for active mana gradient)
- `raw_thermal_w`: float >= 0 (IR plume output in W)
- `terrain_attenuation`: enum member from `terrain_attenuation`
- `attenuation_mult`: float > 0 (channel-specific multiplier applied to effective detection radius)
- `receiver_class`: enum member from `receiver_class`
- `channel_sensitivity`: float >= 0 (receiver-specific weight for the active `signal_channel`)
- `effective_radius_m`: float >= 0 (`base_radius_m * attenuation_mult * channel_sensitivity`)
- `detection_outcome`: `UNDETECTED`, `INVESTIGATE`, `AGGRO_DISRUPT`, or `BLOCKED_ACT_BOUNDARY`

## Receiver Sensitivity Profile (No Identical 4-Channel Vectors)

| `receiver_class` | `EM_RF_FIELD` | `ACOUSTIC_DB` | `MANA_FLUX_GRADIENT` | `THERMAL_IR_PLUME` | Primary Role |
| --- | --- | --- | --- | --- | --- |
| `FAUNA_B02_STAG` | Low (0.15) | High (1.00) | Low (0.20) | Medium (0.45) | Acoustic startle and herd flee |
| `FAUNA_B05_COPPER_MITE` | Very High (1.20) | Low (0.25) | Medium (0.50) | Low (0.30) | Tracks EM leakage and relay bursts |
| `FAUNA_B09_REF_TRACKER` | Medium (0.60) | High (0.95) | Low (0.25) | High (0.90) | Multi-band thermal/acoustic stalker |
| `FAUNA_B25_NULL_MOTH` | Medium (0.40) | Very Low (0.10) | Very High (1.30) | Low (0.20) | Disrupts active mana flux gradients |
| `ACT2_FACTION_PATROL` | High (0.85) | High (0.90) | High (0.80) | Medium (0.65) | Human patrol (Act 2+ only; blocked in Act 1) |

No two receiver rows carry identical 4-channel response vectors.

## Terrain Attenuation Modifiers (Channel-Differentiated)

| `terrain_attenuation` | `EM_RF_FIELD` | `ACOUSTIC_DB` | `MANA_FLUX_GRADIENT` | `THERMAL_IR_PLUME` | Notes |
| --- | --- | --- | --- | --- | --- |
| `OPEN_RIDGE_LOW_LOSS` | 1.00 | 1.00 | 1.00 | 1.00 | Unobstructed reference baseline |
| `BASIN_ECHO_REVERB` | 0.90 | 1.25 | 1.00 | 0.95 | Amplifies acoustic echo; slight EM clutter |
| `SHIELDED_VAULT_HIGH_LOSS` | 0.15 | 0.30 | 0.40 | 0.25 | Blocks unattenuated open-ridge EM range |
| `STORM_NOISE_MASKING` | 0.85 | 0.35 | 0.90 | 0.65 | Heavy acoustic masking; EM/mana remain far clearer |

## Illegal-Combo Guardrails

- Passive RX Idle Watch (2.0 W continuous per `LANE-J:207`) emits zero active RF burst signature (`raw_em_w = 0.0` on `EM_RF_FIELD`).
- `SHIELDED_VAULT_HIGH_LOSS` cannot pass unattenuated open-ridge EM range (`attenuation_mult` for `EM_RF_FIELD` must be strictly < 1.0).
- `ACT2_FACTION_PATROL` cannot detect Act 1 emitters (`detection_outcome = BLOCKED_ACT_BOUNDARY` under strict Act 1 zero live human contact boundary).
- Collapsing all four channels into a single scalar `alert_level` fails the anti-collapse rule.

## Cross-Effects

- `emitter_source x signal_channel` projects mana-pack mounting, relay traffic, guild wards, human casting, and locomotion into one unified detection field.
- `terrain_attenuation` modulates effective detection radius per channel so `STORM_NOISE_MASKING` suppresses `ACOUSTIC_DB` (0.35x) much more strongly than `EM_RF_FIELD` (0.85x) or `MANA_FLUX_GRADIENT` (0.90x).
- `receiver_class` weights diverge deterministically: `FAUNA_B05_COPPER_MITE` prioritizes `EM_RF_FIELD`, while `FAUNA_B25_NULL_MOTH` prioritizes `MANA_FLUX_GRADIENT`.

## Acceptance Criteria

1. Single unified detection field schema expresses emitter outputs in consistent physical units (dB, W, MF/m^3 proxy).
2. All 5 receivers declare distinct 4-channel sensitivity vectors and outcome states.
3. Terrain attenuation table differentiates `OPEN_RIDGE_LOW_LOSS`, `BASIN_ECHO_REVERB`, `SHIELDED_VAULT_HIGH_LOSS`, and `STORM_NOISE_MASKING` per channel.
4. `STORM_NOISE_MASKING` reduces acoustic detection radius significantly more than EM or mana flux detection radii.

## Pre-Code Verification Checks

- Unit test verifies Passive RX Idle Watch (2.0 W) emits zero active RF burst signature while Stealth Ping (8.0 W peak) registers on `EM_RF_FIELD` receivers.
- Sensitivity check confirms no two `receiver_class` rows carry identical 4-channel response vectors.
- Attenuation test confirms `STORM_NOISE_MASKING` yields a lower multiplier on `ACOUSTIC_DB` (0.35) than on `EM_RF_FIELD` (0.85) and `MANA_FLUX_GRADIENT` (0.90).
- Act-boundary test confirms `ACT2_FACTION_PATROL` returns `BLOCKED_ACT_BOUNDARY` for Act 1 emitters.
