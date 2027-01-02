# SUBN-NEW-08: Active Headlamp/Light Concealment Trade-Off, Bioluminescent Lures and Dread-to-Relief Pacing

Owner ticket: `SUBN-NEW-08` (4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Cross-references: `NOISE-SIG-01`, `docs/lanes/LANE-J-COMBAT-STEALTH-DETECTION.md`, `docs/narrative_bible/discovery_pacing_curve.md`, `docs/lanes/LANE-F-BESTIARY-ECOLOGY-ITEM-CATALOG.md`.

## Orthogonal Axes and Exact Member Enums

- `ambient_visibility`: `BRIGHT_DAYLIGHT`, `DUSK_TWILIGHT`, `PITCH_DARK_INTERIOR`, `BIO_GLOW_CAVERN`
- `player_light_state`: `LIGHTS_DARK_STEALTH`, `LOW_RED_WORKLAMP`, `FULL_HEADLAMP_BEAM`, `FLARE_DECOY_DROP`
- `lure_interference`: `NONE_CLEAN`, `ATTRACTS_STALKERS`, `CONFUSES_OPTICS`, `MASKS_OWN_SIGNATURE`
- `tension_cadence_band`: `SAFE_RELIEF_HUB`, `UNEASY_APPROACH`, `HIGH_DREAD_DARK`, `SUDDEN_CHASE_PEAK`

## Illegal-Combo Guardrails

- `FULL_HEADLAMP_BEAM` in `PITCH_DARK_INTERIOR` cannot retain identical stealth concealment as `LIGHTS_DARK_STEALTH`.
- `SAFE_RELIEF_HUB` cannot continuously spawn unprovoked `HIGH_DREAD_DARK` stalker ambushes inside lit safe bulkheads.
- `FLARE_DECOY_DROP` MUST divert `ATTRACTS_STALKERS` threats while opening a temporary stealth exit window.

## Light Concealment and Dread-to-Relief Matrix (Anti-Collapse Baseline)

| `ambient_visibility` | `player_light_state` | `lure_interference` | `tension_cadence_band` | Visibility / Pacing Rule |
| --- | --- | --- | --- | --- |
| `PITCH_DARK_INTERIOR` | `FULL_HEADLAMP_BEAM` | `ATTRACTS_STALKERS` | `HIGH_DREAD_DARK` | Raises enemy detection radius sharply vs dark |
| `DUSK_TWILIGHT` | `LIGHTS_DARK_STEALTH` | `NONE_CLEAN` | `UNEASY_APPROACH` | Minimal visual signature; short clue-read range |
| `BIO_GLOW_CAVERN` | `FLARE_DECOY_DROP` | `CONFUSES_OPTICS` | `SUDDEN_CHASE_PEAK` | Diverts stalkers; creates stealth exit window |
| `BRIGHT_DAYLIGHT` | `LOW_RED_WORKLAMP` | `MASKS_OWN_SIGNATURE` | `SAFE_RELIEF_HUB` | Relief beat; zero unprovoked stalker ambushes |
