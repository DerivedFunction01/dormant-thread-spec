# SUBN-NEW-08: Active Headlamp/Light Concealment Trade-Off, Bioluminescent Lures and Dread-to-Relief Pacing

- Ticket ID: `SUBN-NEW-08`
- Priority: `P1` (`blocking`)
- Seed: Subnautica
- Owner Lanes: `systems`, `narrative`
- Dependency: `NOISE-SIG-01` (unified detection field contract)
- Producer Status: `implemented_unverified` (awaiting independent verifier review)
- Scope: Pre-code deterministic specification only. Zero runtime LLM calls, zero visual or audio asset contracts.
- Anchors: `docs/lanes/LANE-J-COMBAT-STEALTH-DETECTION.md:532`, `docs/narrative_bible/discovery_pacing_curve.md:1`, `docs/lanes/LANE-F-BESTIARY-ECOLOGY-ITEM-CATALOG.md:1517`

## 1. Orthogonal 4-Axis State Space (256 States)

The lighting, concealment, lure-interference, and pacing state machine defines four orthogonal axes yielding `4 x 4 x 4 x 4 = 256` discrete states per actor and zone cell:

1. `ambient_visibility`:
   - `BRIGHT_DAYLIGHT`
   - `DUSK_TWILIGHT`
   - `PITCH_DARK_INTERIOR`
   - `BIO_GLOW_CAVERN`
2. `player_light_state`:
   - `LIGHTS_DARK_STEALTH`
   - `LOW_RED_WORKLAMP`
   - `FULL_HEADLAMP_BEAM`
   - `FLARE_DECOY_DROP`
3. `lure_interference`:
   - `NONE_CLEAN`
   - `ATTRACTS_STALKERS`
   - `CONFUSES_OPTICS`
   - `MASKS_OWN_SIGNATURE`
4. `tension_cadence_band`:
   - `SAFE_RELIEF_HUB`
   - `UNEASY_APPROACH`
   - `HIGH_DREAD_DARK`
   - `SUDDEN_CHASE_PEAK`

## 2. Visibility, Detection, and Pacing Schema Contract

Every evaluated actor/observer pair exposes the following deterministic fields (coupled to `NOISE-SIG-01`):

- `ambient_visibility`: enum from Axis 1
- `player_light_state`: enum from Axis 2
- `lure_interference`: enum from Axis 3
- `tension_cadence_band`: enum from Axis 4
- `player_inspect_radius_m`: effective clue/terrain read range in meters (non-negative float)
- `receiver_visual_detect_radius_m`: effective predator/faction visual detection radius in meters (non-negative float)
- `decoy_redirect_target`: optional `{flare_id, x, y, z, ttl_ticks}` active when `player_light_state == FLARE_DECOY_DROP`
- `relief_debt_ticks`: monotonic counter incremented in `HIGH_DREAD_DARK` and `SUDDEN_CHASE_PEAK` so the pacing controller enforces `SAFE_RELIEF_HUB` recovery windows
- `last_state_tick`: integer monotonic tick index

Deterministic scaling multipliers (illustrative pre-code baselines):
- `player_light_state` on `(inspect_radius_mult, detect_radius_mult)`:
  - `LIGHTS_DARK_STEALTH`: `(0.35, 0.40)`
  - `LOW_RED_WORKLAMP`: `(0.70, 0.65)`
  - `FULL_HEADLAMP_BEAM`: `(1.60, 1.85)`
  - `FLARE_DECOY_DROP`: `(1.10, 0.55)` for actor self-signature (while flare origin draws `2.20` lure radius)

## 3. Cross-Effects and Deterministic Pacing Rules

1. **Ambient Visibility x Player Light (`ambient_visibility x player_light_state`):**
   - Toggling from `LIGHTS_DARK_STEALTH` to `FULL_HEADLAMP_BEAM` strictly increases both `player_inspect_radius_m` and `receiver_visual_detect_radius_m`, sharpest in `PITCH_DARK_INTERIOR`.
   - `LOW_RED_WORKLAMP` offers an intermediate stealth-compatible read band for close-range inspection with markedly lower observer detection radius than `FULL_HEADLAMP_BEAM`.
   - `BIO_GLOW_CAVERN` raises baseline ambient visibility and partially enables `MASKS_OWN_SIGNATURE` or `CONFUSES_OPTICS` depending on lure density.
2. **Flare Decoy Redirection (`FLARE_DECOY_DROP x ATTRACTS_STALKERS`):**
   - Dropping a flare shifts active `ATTRACTS_STALKERS` attention vectors to `decoy_redirect_target` for `ttl_ticks`, dropping the actor's own visual detection radius and opening a deterministic stealth exit window.
3. **Dread-to-Relief Pacing (`tension_cadence_band`):**
   - Sustained ticks in `HIGH_DREAD_DARK` or `SUDDEN_CHASE_PEAK` accumulate `relief_debt_ticks`.
   - Once `relief_debt_ticks` crosses the pacing threshold, the controller guarantees access to a `SAFE_RELIEF_HUB` beat (lit sealed bulkhead or quiet overlook) before escalating another dread cycle.

## 4. Illegal-Combo Guardrails

Implementations and validation harnesses must reject the following invalid combinations:

1. `FULL_HEADLAMP_BEAM` in `PITCH_DARK_INTERIOR` must NOT retain identical or lower `receiver_visual_detect_radius_m` than `LIGHTS_DARK_STEALTH`.
2. `SAFE_RELIEF_HUB` must NOT continuously spawn unprovoked `HIGH_DREAD_DARK` stalker ambushes inside lit, sealed safe bulkheads.
3. `FLARE_DECOY_DROP` with `ATTRACTS_STALKERS` active must NOT ignore `decoy_redirect_target` while the flare remains within `ttl_ticks`.
4. `LIGHTS_DARK_STEALTH` in `PITCH_DARK_INTERIOR` must NOT grant equal or greater `player_inspect_radius_m` than `FULL_HEADLAMP_BEAM`.

## 5. Anti-Collapse Baseline Matrix (Representative Rows)

Light toggles must create real risk/reward visibility tradeoffs coupled directly to detection fields and dread-to-relief pacing.

| Ambient Visibility | Player Light State | Lure Interference | Tension Cadence | Deterministic Outcome |
| --- | --- | --- | --- | --- |
| `BRIGHT_DAYLIGHT` | `LIGHTS_DARK_STEALTH` | `NONE_CLEAN` | `UNEASY_APPROACH` | High baseline sight; headlamp toggle adds minimal contrast |
| `DUSK_TWILIGHT` | `LOW_RED_WORKLAMP` | `NONE_CLEAN` | `UNEASY_APPROACH` | Moderate close read range; low silhouette exposure |
| `PITCH_DARK_INTERIOR` | `LIGHTS_DARK_STEALTH` | `NONE_CLEAN` | `HIGH_DREAD_DARK` | Minimal read range; minimal visual detection radius |
| `PITCH_DARK_INTERIOR` | `FULL_HEADLAMP_BEAM` | `ATTRACTS_STALKERS` | `SUDDEN_CHASE_PEAK` | Max clue read range; sharp detection spike triggers pursuit |
| `PITCH_DARK_INTERIOR` | `FLARE_DECOY_DROP` | `ATTRACTS_STALKERS` | `HIGH_DREAD_DARK` | Stalkers divert to flare origin; stealth exit window opens |
| `BIO_GLOW_CAVERN` | `LOW_RED_WORKLAMP` | `CONFUSES_OPTICS` | `UNEASY_APPROACH` | Ambient glow scatters optics; degraded target lock |
| `BIO_GLOW_CAVERN` | `LIGHTS_DARK_STEALTH` | `MASKS_OWN_SIGNATURE` | `HIGH_DREAD_DARK` | Background bioluminescence masks actor visual signature |
| `DUSK_TWILIGHT` | `LOW_RED_WORKLAMP` | `NONE_CLEAN` | `SAFE_RELIEF_HUB` | Lit safe bulkhead resets `relief_debt_ticks`; zero ambush spawn |

## 6. Acceptance Criteria and Verification Checks

- **AC-1:** Lighting state deterministically updates both `player_inspect_radius_m` and `receiver_visual_detect_radius_m` across all 256 states.
- **AC-2:** Pacing controller enforces `SAFE_RELIEF_HUB` relief beats after sustained dread peaks.
- **VC-1 (Detection Contrast):** Stealth test verifies `FULL_HEADLAMP_BEAM` strictly raises `receiver_visual_detect_radius_m` over `LIGHTS_DARK_STEALTH` in `PITCH_DARK_INTERIOR`.
- **VC-2 (Decoy Redirect):** Decoy test confirms `FLARE_DECOY_DROP` redirects `ATTRACTS_STALKERS` toward `decoy_redirect_target` for `ttl_ticks`.
- **VC-3 (Relief Safety):** Pacing test confirms `SAFE_RELIEF_HUB` never spawns unprovoked `HIGH_DREAD_DARK` stalker ambushes inside lit safe bulkheads.
