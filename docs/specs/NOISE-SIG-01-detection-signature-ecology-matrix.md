# NOISE-SIG-01: Detection Signature Ecology Matrix

Ticket: `NOISE-SIG-01` (owner `systems`, state `implemented_unverified`).
Title: Shared EM/Acoustic/Mana Detection Signature Ecology (Multiplying 4-Axis Matrix): Unify player mana-pack mounting, relay traffic, guild wards, and human casting into one shared detection field read by Act 1 fauna (B-02, B-05, B-09, B-25) and Act 2+ factions. 4 orthogonal axes yield 5 x 4 x 4 x 5 = 400 emitter-receiver-terrain couplings.

## Dimensions

- `emitter_source`: PLAYER_MANA_PACK_MOUNT, RELAY_TX_BURST, GUILD_ACTIVE_WARD, HUMAN_CAST_CYCLE, BOT_LOCOMOTION_MOTOR
- `receiver_class`: FAUNA_B02_STAG, FAUNA_B05_COPPER_MITE, FAUNA_B09_REF_TRACKER, FAUNA_B25_NULL_MOTH, ACT2_FACTION_PATROL
- `signal_channel`: EM_RF_FIELD, ACOUSTIC_DB, MANA_FLUX_GRADIENT, THERMAL_IR_PLUME
- `terrain_attenuation`: OPEN_RIDGE_LOW_LOSS, BASIN_ECHO_REVERB, SHIELDED_VAULT_HIGH_LOSS, STORM_NOISE_MASKING

## Anti-Collapse Rule

Switching emitter_source or terrain_attenuation must produce measurably different detection radii across at least 3 receiver_class targets; collapsing all sensors into one scalar 'alert_level' fails the gate.

## Illegal Combo Guardrails

- Passive RX Idle Watch (2.0 W continuous per LANE-J:207) emits zero active RF burst signature.
- SHIELDED_VAULT_HIGH_LOSS cannot pass unattenuated open-ridge EM range.
- ACT2_FACTION_PATROL cannot detect Act 1 emitters (strict Act 1 zero live human contact boundary).

## Acceptance Criteria

- Single unified detection field schema expresses emitter outputs in consistent physical units (dB, W, MF/m^3 proxy).
- Each target receiver (B-02, B-05, B-09, B-25, Act 2+ patrols) declares distinct channel sensitivity weights and aggro/investigate thresholds.
- Terrain attenuation table covers open ridge, basin echo, shielded vault, and storm masking.
- Anti-shallow gate: deterministic test proves storm masking reduces acoustic detection differently than EM/mana flux.

## Verification Checks

- Cross-check against `tools/gate/check.py` and `tools/reconciliation.py` with zero restated canonical watt or mass literals.
- Confirm Act 1 detection ecology restricts responses to automated sensors and wildlife (zero live human patrol contact).
