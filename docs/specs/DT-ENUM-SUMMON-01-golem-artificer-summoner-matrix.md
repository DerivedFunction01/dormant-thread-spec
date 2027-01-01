# DT-ENUM-SUMMON-01: Turing-Complete Magic, Autonomous Golem Crafting and Artificer-Summoner Companions (4-Axis Matrix)

Owner ticket: `DT-ENUM-SUMMON-01` (4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Linked existing tickets (no duplication): `BOTW-NEW-07` (multi-solution rune-combining grammar), `MUSH-NEW-03` (literacy/cipher gates for rune syntax), `SUBN-NEW-09` (forensic checks on predecessor construct logs), `GAP-FRIR-11` (Act 1 solitude and decompression beats).
Cross-references: `docs/decisions/ADR-002-protagonist-body.md` (Option 3 mana-inert Prime Body), `docs/lanes/LANE-B-RUNE-MAGIC-SPEC.md` (external rune circuits/crystals), `docs/lanes/LANE-F-BESTIARY-ECOLOGY-ITEM-CATALOG.md` (`B-27` Ruin Sentinel Golem `480.0 kg`, `B-28` Rogue-UAV `4.2 kg`, `BOSS-01` Sunken Lockkeeper `2,850.0 kg`), `DT-ENUM-FC-PASS-01` in `docs/specs/` (cover suspicion multiplier).

## Scope, Option 3 Mana-Inert Invariant, and RTS Boundary

- **Option 3 Mana-Inert Prime Body (Hard Invariant):** The protagonist Prime Body carries **zero internal mana pool**. Every magical, rune, or construct power draw executes strictly through external crystal cells, ambient flux harvesters, inlaid rune circuits, or Pod tether energy buses.
- **Small-Cap Autonomous Artificer-Summoner (NOT RTS Army / Factory Micro):** Active deployed companion cap is strictly **1 to 3 concurrent units**. This preserves Act 1 solitude, tactile engineering stakes, and scarce onboard/Pod compute and memory tradeoffs, explicitly rejecting RTS swarm armies or automated factory-line unit spam.
- **Per-Unit Autonomous Loop Capabilities:** Each deployed golem/companion executes deterministic local HTN loops (`mine`, `haul`, `scout`, `fight`, `repair`) using its **own local compute, crystal, or mana-circuit budget**. Offloading routine hazard/labor loops onto locally crafted golems spares the player's scarce, irreplaceable original electronic drones (`MICRO_SCOUT_DRONE`).
- **Shared Compute, Memory, and Disk Pruning Stakes:** Chassis hardware is **rebuildable** from local stone/alloy/ceramic stock; **diverged, un-backed-up companion memory** stored in limited onboard/Pod shards is **permanently lost** if the shard is pruned or destroyed outside relay/dock backup range.
- **Zero Runtime LLM APIs:** All golem behavior loops, rune-loop compilations, relay blackouts, and suspicion multipliers run deterministically on finite-state machines and resource budgets.

## Orthogonal Axes and Exact Member Enums

- `construct_class`: `MICRO_SCOUT_DRONE`, `UTILITY_HAULER_FRAME`, `COMBAT_SENTINEL_GOLEM`, `HUMANOID_COMPANION_SHELL`
- `autonomy_control_tier`: `HARDWIRED_RUNE_LOOP`, `RELAY_TETHERED_REMOTE`, `DISTILLED_PACKET_TASK`, `ONBOARD_AI_PERSISTENT`
- `resource_power_anchor`: `LOCAL_CRYSTAL_CELL`, `SHARED_POD_TETHER`, `AMBIENT_FLUX_HARVESTER`, `HYBRID_CAPACITOR_BUS`
- `summon_lifecycle_state`: `FABRICATED_ACTIVE`, `RECALLED_STORED_PACKED`, `BLACKOUT_DEGRADED_SOLO`, `DAMAGED_MEMORY_AT_RISK`

Cartesian product: 4 x 4 x 4 x 4 = 256 discrete construct-summoning states.

## Drones vs. Golems Material and Mass Taxonomy

| Class Token | Mass Range (kg) | Canonical Anchor | Primary Materials & Power Substrate | Mana Coupling | Primary Autonomous Role |
| --- | --- | --- | --- | --- | --- |
| `MICRO_SCOUT_DRONE` | `2 to 15 kg` | Predecessor electronic (`B-28` Rogue-UAV = `4.2 kg`) | Scarce late-2020s / early-2030s alloy, PCB, Li-ion flight pack | **Mana-inert** (zero rune circuit) | High-value recon, RF relay, optical scanning (irreplaceable) |
| `UTILITY_HAULER_FRAME` | `20 to 80 kg` | Player-built local utility golem | Local timber, iron, limestone/basalt, chalk or inlaid rune bus, crystal cell | External crystal / rune bus | Autonomous mining, hauling, routine field repair |
| `COMBAT_SENTINEL_GOLEM` | `200 to 500 kg` | Matches `B-27` Ruin Sentinel Golem (`480.0 kg`) | Basalt/limestone core, SiC-ceramic plates, inlaid rune circuits, capacitor crystal core | External capacitor crystal + rune bus | Autonomous combat, pressure-plate tanking, perimeter hold |
| `HUMANOID_COMPANION_SHELL` | `60 to 120 kg` | Articulated humanoid companion frame | Ceramic/alloy frame, rune-wired actuators, onboard AI memory shard | External rune bus + shard power | Passes better at range vs. heavy cover scrutiny; skilled escort |
| *Stationary Vault-Class (Ref Only, Non-Deployable)* | `1,000 to 3,000 kg` | Matches `BOSS-01` Sunken Lockkeeper (`2,850.0 kg`) | Anchored/railed SiC composite, heavy bronze/brass hydraulics | Fixed vault conduit | **Non-portable site-defense construct only** (not in 1 to 3 player summon cap) |

## Ruin Sentinel Reverse-Engineering Storyline (`B-27` to Iterative Field Builds)

Causal progression from Act 1 ruin discovery through autonomous companion deployment (strictly zero runtime LLM, deterministic Pod simulation, and Option 3 mana-inert Prime Body):
1. **Non-Lethal Disable & Access (`B-27` Ruin Sentinel Golem, `480.0 kg`):** Interrupt external inlaid surface rune trace with dry non-conductive basalt powder or a clay wedge (`LANE-F:478`; pauses construct `90 s` cleanly with zero damage).
2. **Surface Scan & Specimen Recovery:** Scan the exposed surface rune circuit topology, masonry/limestone core, SiC-ceramic mosaic plates, and brass counterweight bushings (`LANE-F:479..483`) without requiring destructive demolition.
3. **Deterministic Pod Rune Bench Simulation:** Run offline fault-tolerant reconstruction simulations on the Pod's heavier frontier model (gated by wake power and compute quota) to compile a validated schematic and identify unstable resonance loops before field fabrication.
4. **Iterative Field Build Ladder (`v0` -> `v3`):** Each iteration is strictly gated by compute budget, local materials, and elapsed Act 1 / burn-in days:
   - `v0_sim_sketch`: Digital Rune Bench schematic only (`0 kg` field mass; validates loop closure, zero deployment).
   - `v1_crude_proxy`: Local timber/limestone `UTILITY_HAULER_FRAME` (`20 to 80 kg`), chalk rune bus, `HARDWIRED_RUNE_LOOP` (`mine`/`haul` only; spares scarce electronic drones).
   - `v2_field_unit`: Reinforced basalt/SiC-ceramic `COMBAT_SENTINEL_GOLEM` (`200 to 500 kg`), inlaid rune circuits, capacitor crystal core, `DISTILLED_PACKET_TASK` or `RELAY_TETHERED_REMOTE`.
   - `v3_autonomous_shell`: Articulated `HUMANOID_COMPANION_SHELL` (`60 to 120 kg`), rune-wired actuators, onboard AI memory shard, `ONBOARD_AI_PERSISTENT` (survives final relay-free zone).

## Pre-Opener & Elapsed-Time Coupling (`PREOP-BURN-IN-SIM-01` Tie-In)

`elapsed_time_band` and `LANE-L` `fc_readiness_delay_days` jointly gate BOTH Act 1 exploration coverage AND how far the golem reverse-engineering ladder advances prior to First Contact (zero protagonist pause privilege on the shared world tick clock):

| `elapsed_time_band` | `fc_readiness_delay_days` | Exploration Coverage | Max Pre-FC Golem Build Stage | Tradeoff vs. Living World (`LANE-L`) |
| --- | --- | --- | --- | --- |
| `TOO_EARLY_UNPREPPED` | `0 to 10 d` | Zone 0 to 1 rim only | `v0_sim_sketch` (no field golem) | Lowest world fog; player enters FC vulnerable and relying on scarce electronic drones |
| `FAST_NOMINAL` | `11 to 35 d` | Zones 0 to 2, partial Zone 3 | `v1_crude_proxy` (`UTILITY_HAULER_FRAME`) | `T1` contact open; local hauler spares `MICRO_SCOUT_DRONE` |
| `BALANCED_NOMINAL` | `36 to 75 d` | Full Zones 0 to 3 + `B-27` vault scan | `v2_field_unit` (`COMBAT_SENTINEL_GOLEM`) | `T2` negotiations open; moderate `fc_imprint_ratio` (~`0.33`) and `fc_world_fog_level` (~`0.39`) |
| `TOO_LATE_DEGRADED` | `>= 76 d` (up to `145+ d`) | Deep ruin mastery + Rune Bench sweeps | `v3_autonomous_shell` (`HUMANOID_COMPANION_SHELL`) | Highest autonomous capability, but risks `PRESUMED_DEAD_RETURN` / `TOO_LATE_SOLO` (`0.85` fog) |

Tied to `PREOP-BURN-IN-SIM-01`: burn-in simulation hours accumulate monotonically alongside `fc_readiness_delay_days`; faster pre-FC rushes cap simulation confidence and lock `v2_field_unit` / `v3_autonomous_shell` behind post-contact workshop time.

## Humanoid-Cover Suspicion Multiplier (Bridge to `DT-ENUM-FC-PASS-01`)

When accompanied by visible constructs inside inhabited Act 2+ settlements, `observer_scrutiny_tier` checks in `DT-ENUM-FC-PASS-01` apply a deterministic `companion_cover_multiplier`:
- `RECALLED_STORED_PACKED`: `1.00x` (baseline cover; no visible anomaly).
- `MICRO_SCOUT_DRONE` (airborne/active in LOS): `1.45x` (scarce alien rotor/RF emission immediately spikes `TECH_RUNE_INSPECTOR` scrutiny).
- `UTILITY_HAULER_FRAME` (visible): `1.20x` (crude timber/stone cart frame blends partially near frontier workshops; flags guild charter checks in cities).
- `COMBAT_SENTINEL_GOLEM` (visible): `2.10x` (massive `200 to 500 kg` basalt/SiC sentinel provokes rapid `CAUTIOUS_WATCH_GUARD` and `FACTION_HOSTILE_HUNTER` escalation).
- `HUMANOID_COMPANION_SHELL` (cloaked/armored): `1.15x` at long range / `1.65x` at close inspection (passes better at distance than non-humanoid frames, but triggers heavy scrutiny on actuator or shard scans).
- Multiple concurrent active companions compound multiplicatively (capped at `3.00x` before forced standoff trigger).

- **Cultural-Familiarity Cross-Link (`DT-ENUM-FC-PASS-01`):** Because medieval observers recognize golems (`ECCENTRIC_ARTIFICER`, `SUMMONER_INITIATE`, `RUIN_SCHOLAR`) but lack any mental model for silent mana-inert electronic drones (`UNCLASSIFIED_ANOMALY`, `HERESY_OR_CURSE_ALARM`), deploying `GOLEM_ONLY` with an armored knight silhouette can lower alien panic relative to `ELECTRONIC_DRONES_ONLY`, while `MIXED_DRONE_AND_GOLEM` triggers the sharpest contradiction/curiosity spike (`familiar_golem_misclassification`).

## Illegal-Combo Guardrails

- Active deployed construct count (`FABRICATED_ACTIVE` + `BLACKOUT_DEGRADED_SOLO`) cannot exceed `3` (strict small-cap artificer-summoner limit).
- `ONBOARD_AI_PERSISTENT` requires an explicit onboard compute and memory budget deduction AND must remain operable inside the final relay-free zone (`BLACKOUT_DEGRADED_SOLO` fallback allowed without Pod tether).
- `SHARED_POD_TETHER` cannot sustain `FABRICATED_ACTIVE` inside a relay-free blackout zone; entering blackout forces transition to `BLACKOUT_DEGRADED_SOLO` (if local crystal exists) or `RECALLED_STORED_PACKED` / powered-down idle.
- `MICRO_SCOUT_DRONE` cannot declare a mana crystal or inlaid rune bus as its primary `resource_power_anchor` without an explicit hardware retrofit ticket (strictly mana-inert predecessor electronics by default).
- Stationary vault-class constructs (`1,000 to 3,000 kg`, `BOSS-01` scale) cannot enter player `summon_lifecycle_state == RECALLED_STORED_PACKED` or portable inventory.
- Option 3 invariant: no construct recipe or tether may grant the Prime Body an internal mana pool.

## Anti-Collapse Baseline Table (8 Representative States)

| Row | `construct_class` | `autonomy_control_tier` | `resource_power_anchor` | `summon_lifecycle_state` | Operational & Memory Stake |
| --- | --- | --- | --- | --- | --- |
| 1 | `MICRO_SCOUT_DRONE` | `RELAY_TETHERED_REMOTE` | `LOCAL_CRYSTAL_CELL` | `FABRICATED_ACTIVE` | High-value recon loop; Li-ion pack drains; irreplaceable if crashed |
| 2 | `MICRO_SCOUT_DRONE` | `DISTILLED_PACKET_TASK` | `HYBRID_CAPACITOR_BUS` | `BLACKOUT_DEGRADED_SOLO` | Executes last cached waypoint sweep; returns silently on low charge |
| 3 | `UTILITY_HAULER_FRAME` | `HARDWIRED_RUNE_LOOP` | `LOCAL_CRYSTAL_CELL` | `FABRICATED_ACTIVE` | Mines and hauls ore locally on chalk rune loop; spares electronic drone |
| 4 | `UTILITY_HAULER_FRAME` | `HARDWIRED_RUNE_LOOP` | `AMBIENT_FLUX_HARVESTER` | `RECALLED_STORED_PACKED` | Flat-packed timber/stone rig ready for field reassembly |
| 5 | `COMBAT_SENTINEL_GOLEM` | `DISTILLED_PACKET_TASK` | `HYBRID_CAPACITOR_BUS` | `FABRICATED_ACTIVE` | Holds narrow breach (`200 to 500 kg`); heavy `2.10x` settlement suspicion |
| 6 | `COMBAT_SENTINEL_GOLEM` | `RELAY_TETHERED_REMOTE` | `SHARED_POD_TETHER` | `BLACKOUT_DEGRADED_SOLO` | Drops tether cleanly to defensive hold; zero Pod link inside blackout |
| 7 | `HUMANOID_COMPANION_SHELL` | `ONBOARD_AI_PERSISTENT` | `HYBRID_CAPACITOR_BUS` | `FABRICATED_ACTIVE` | Deducts shared compute/RAM; survives final relay-free zone intact |
| 8 | `HUMANOID_COMPANION_SHELL` | `ONBOARD_AI_PERSISTENT` | `LOCAL_CRYSTAL_CELL` | `DAMAGED_MEMORY_AT_RISK` | Shell rebuildable from ceramic stock; un-backed-up shard memory permanently lost if destroyed |

## Explicit Schema Contract

```json
{
  "schema_id": "dormant_thread.dt_enum_summon_01.v1",
  "construct_id": "string (unique unit ID)",
  "construct_class": "MICRO_SCOUT_DRONE | UTILITY_HAULER_FRAME | COMBAT_SENTINEL_GOLEM | HUMANOID_COMPANION_SHELL",
  "autonomy_control_tier": "HARDWIRED_RUNE_LOOP | RELAY_TETHERED_REMOTE | DISTILLED_PACKET_TASK | ONBOARD_AI_PERSISTENT",
  "resource_power_anchor": "LOCAL_CRYSTAL_CELL | SHARED_POD_TETHER | AMBIENT_FLUX_HARVESTER | HYBRID_CAPACITOR_BUS",
  "summon_lifecycle_state": "FABRICATED_ACTIVE | RECALLED_STORED_PACKED | BLACKOUT_DEGRADED_SOLO | DAMAGED_MEMORY_AT_RISK",
  "dry_mass_kg": "float (bounded by taxonomy mass range; 1000-3000 kg excluded as stationary)",
  "active_companion_slot": "integer (1..3 hard cap; null if RECALLED_STORED_PACKED)",
  "local_compute_budget_mu": "integer (>=0; companion self-sustains routine loops)",
  "prime_body_compute_deduction_mu": "integer (>0 required for ONBOARD_AI_PERSISTENT)",
  "memory_shard_backed_up": "boolean (false puts diverged memory at permanent loss risk)",
  "build_iteration_stage": "v0_sim_sketch | v1_crude_proxy | v2_field_unit | v3_autonomous_shell",
  "preop_burn_in_band": "TOO_EARLY_UNPREPPED | FAST_NOMINAL | BALANCED_NOMINAL | TOO_LATE_DEGRADED",
  "cover_suspicion_multiplier": "float (1.00 to 3.00 fed into DT-ENUM-FC-PASS-01)"
}
```

## Acceptance Criteria and Pre-Code Checks

1. `AC-SUMMON-01`: All 4 axes preserve exact 4-member closed enums (256 states) and enforce the strict 1 to 3 active companion cap (NOT RTS swarm micro).
2. `AC-SUMMON-02`: Option 3 mana-inert Prime Body invariant holds across all power anchors (zero internal mana pool).
3. `AC-SUMMON-03`: Drones vs. golems material/mass taxonomy table explicitly distinguishes `MICRO_SCOUT_DRONE` (`2 to 15 kg`, `B-28` `4.2 kg`), `UTILITY_HAULER_FRAME` (`20 to 80 kg`), `COMBAT_SENTINEL_GOLEM` (`200 to 500 kg`, `B-27` `480.0 kg`), `HUMANOID_COMPANION_SHELL` (`60 to 120 kg`), and stationary vault-class (`1,000 to 3,000 kg`, `BOSS-01` `2,850.0 kg`).
4. `AC-SUMMON-04`: `ONBOARD_AI_PERSISTENT` records explicit compute deduction and survives the relay-free final zone; un-backed-up shard loss is permanent while chassis hardware stays rebuildable.
5. `PC-SUMMON-01`: Validator rejects active companion count > 3, rejects `SHARED_POD_TETHER` remaining `FABRICATED_ACTIVE` during blackout, and rejects portable recall of stationary vault-class mass (`>= 1,000 kg`).
6. `PC-SUMMON-02`: Zero banned separators (`U+2014`, `U+2013`, `U+00B7`) and zero runtime LLM API references.
