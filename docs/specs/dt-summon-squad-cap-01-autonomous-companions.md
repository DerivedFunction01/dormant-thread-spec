# DT-SUMMON-SQUAD-CAP-01: Autonomous Companions and Small-Cap Squad Envelope

Status: implemented_unverified
Ticket: DT-SUMMON-SQUAD-CAP-01
Owner lane: systems
Scope: Headless specification and planner contract only (zero visual, animation, UI chrome, or audio asset contracts).

## 1. Purpose and Single-Owner Scope

This specification owns the active-unit cap, autonomous loop state machine, hardware-tier mass envelopes, and illegal-combination guardrails for companion units in Dormant Thread.

It explicitly excludes:
- Golem chassis-vs-memory persistence and human companion pruning stakes (owned separately by the memory-stakes specification).
- Reverse-engineering progression and salvage unlock trees for construct fabrication (owned separately by the golem reverse-engineering specification).
- Full real-time strategy (RTS) mechanics. Companion play is strictly bounded to a small-cap personal squad (`1-3` active autonomous units).

## 2. Small-Cap Active Unit Invariant (NOT Full RTS)

At any simulation tick, the player's roaming active companion squad satisfies:

```text
0 <= active_roaming_units <= 3
```

Normal deployed play operates in the `1-3` active-unit band. `0` is valid only when no units are deployed, all deployed units are disabled/destroyed, or the player explicitly recalls/parks every unit.

Explicit non-RTS prohibitions:
1. **No army scaling:** No supply-food expansion, no building-to-cap escalation, and no concurrent active roaming count above `3`.
2. **No box-select RTS micro:** Players issue single-unit or squad-level high-level directives (`mine`, `haul`, `scout`, `fight`, `repair`, plus `hold` / `recall`), never frame-accurate waypoint chains, formation spreadsheets, or split-group battle lines across dozens of agents.
3. **No macro production queues:** Fabricating or repairing a replacement unit happens through discrete physical workshop/site actions, never infinite queued rallies or automated clone factories.
4. **Stationary class separation:** A `1,000-3,000 kg` stationary vault-class golem occupies a fixed site slot (`is_stationary = true`) and cannot roam with an expedition squad. Its site registration does not unlock mobile RTS defense spam; at most one stationary vault-class anchor is active per defended site node unless a site-specific ruling explicitly permits more.

## 3. Hardware Tiers and Mass Envelopes

Companion units fall into two materially distinct tiers: scarce electronic drones (salvage-bounded, non-local silicon/optics supply) and locally built limestone/basalt/SiC-ceramic golems (three distinct mass classes).

| Tier / Class | Mass Envelope (kg) | Fabrication / Origin | Mobility Class | Primary Allowed Loops | Local Reproducibility |
| --- | --- | --- | --- | --- | --- |
| Scarce Electronic Drone | `<5-15` (`>0` and `<15`) | Pre-collapse / salvage-bounded electronics | Airborne or tight-aperture mobile | `scout`, light `repair` (diagnostics/relay assist) | Non-local; scarce replacement parts required |
| Golem: Hauler | `20-80` | Local limestone, basalt, or SiC-ceramic build | Mobile ground (roaming) | `haul`, `mine` (light/surface), `repair` (carry parts) | Locally rebuildable chassis |
| Golem: Sentinel | `200-500` | Local limestone, basalt, or SiC-ceramic build | Mobile ground (heavy/escort) | `fight`, heavy `mine`, heavy `haul`, `repair` (bracing) | Locally rebuildable chassis |
| Golem: Stationary Vault-Class | `1,000-3,000` | Local limestone, basalt, or SiC-ceramic build | Stationary fixed emplacement | Fixed `fight` (perimeter/anchor), site `repair` (structural relay) | Locally rebuildable on fixed foundation |

Key anti-collapse invariants:
- Electronic drones are strictly lighter than the lightest golem class (`<15 kg` vs `20 kg` floor). They never carry bulk ore loads or tank sustained frontal melee.
- Golems substitute mass, local masonry/ceramic fabrication, and simple robust actuators for scarce electronic miniaturization.
- SiC-ceramic upgrades increase thermal/wear tolerance inside a golem's declared mass envelope without turning a golem into a stealth drone or violating the mass band.

## 4. Autonomous Loop Contract

Every active unit runs one deterministic autonomous loop from the closed set:

```text
LOOP_SET = { "mine", "haul", "scout", "fight", "repair" }
```

Control states outside active tasking are `idle`, `hold`, and `recall`.

| Loop | Objective | Permitted Classes | Required Target | Terminal / Abort Conditions |
| --- | --- | --- | --- | --- |
| `mine` | Extract reachable material node into loose pickup units | `golem_hauler` (light/surface), `golem_sentinel` (heavy/dense) | `node_id` with non-zero yield | Node depleted, tool integrity below floor, threat interrupt above threshold, leash exceeded |
| `haul` | Move loose cargo between source and dropoff anchor | `golem_hauler` (primary), `golem_sentinel` (heavy salvage) | `source_id`, `dropoff_id`, `cargo_mass_kg` | Cargo delivered, route blocked, load exceeds `max_cargo_kg`, dropoff full |
| `scout` | Survey terrain, openings, or hostile signatures within leash | `drone_electronic` (primary), `golem_hauler` (ground-only fallback) | `sector_id` or `radius_m` | Sector swept, signal loss, battery/charge floor, hostile proximity abort |
| `fight` | Screen threats, hold perimeter, or suppress assigned target | `golem_sentinel` (mobile), `golem_vault` (fixed-sector only) | `threat_id` or `perimeter_zone_id` | Threat neutralized/withdrawn, chassis integrity critical, player `recall` |
| `repair` | Patch damaged chassis, relays, or site structures | `drone_electronic` (diagnostics/micro), `golem_hauler` (part shuttle), `golem_sentinel` (heavy lift), `golem_vault` (fixed site self/anchor assist) | `target_unit_id` or `structure_id`, required `materials` | Target restored, required material exhausted, hostile interrupt |

Determinism and autonomy boundaries:
- Units evaluate local safety thresholds (battery/charge floor, structural integrity floor, leash radius, and unreachable path timeout) autonomously and fall back to `hold` or `recall` without requiring player micromanagement.
- A player directive overrides the unit's current loop on the next tick boundary, subject to legality validation (Section 6).
- If a loop aborts due to damage, depletion, or path blockage, the unit emits a concise structured failure event (`reason_code`, `unit_id`, `loop`, `tick`) rather than silently stalling.

## 5. Typed Schema Contract

Minimal canonical data shape for unit specs, squad state, and loop orders:

```json
{
  "unit_spec": {
    "unit_id": "string (unique)",
    "tier": "drone_electronic | golem_local",
    "unit_class": "drone_electronic | golem_hauler | golem_sentinel | golem_vault",
    "material_family": "electronics_composite | limestone | basalt | sic_ceramic",
    "mass_kg": "number (must satisfy class mass envelope)",
    "is_stationary": "boolean (true iff unit_class == golem_vault)",
    "allowed_loops": ["mine | haul | scout | fight | repair"],
    "max_cargo_kg": "number (>= 0; 0 for drone_electronic and golem_vault)",
    "counts_toward_roaming_cap": "boolean (false iff is_stationary)"
  },
  "squad_state": {
    "active_roaming_unit_ids": ["string (length 0..3, normal active play 1..3)"],
    "active_roaming_cap": 3,
    "site_vault_unit_ids": ["string (fixed emplacements only)"]
  },
  "loop_order": {
    "order_id": "string",
    "unit_id": "string",
    "loop": "mine | haul | scout | fight | repair",
    "target_ref": "string",
    "issued_by": "player | fallback_policy",
    "leash_radius_m": "number (> 0)"
  },
  "loop_abort_event": {
    "unit_id": "string",
    "loop": "mine | haul | scout | fight | repair",
    "reason_code": "NODE_DEPLETED | PATH_BLOCKED | CARGO_OVERLOAD | CHARGE_LOW | INTEGRITY_CRITICAL | SIGNAL_LOSS | MATERIAL_EXHAUSTED | THREAT_INTERRUPT | PLAYER_RECALL | ILLEGAL_ORDER",
    "tick": "integer (>= 0)"
  }
}
```

## 6. Illegal-Combo Guardrails

Validators and runtime dispatch reject any state transition or order matching these illegal combinations with `reason_code = "ILLEGAL_ORDER"`:

1. **Cap overflow:** `len(active_roaming_unit_ids) > 3` (blocks RTS squad inflation).
2. **Roaming vault-class:** `unit_class == "golem_vault"` with `is_stationary == false`, `counts_toward_roaming_cap == true`, or assignment to `haul` / roaming `scout` / roaming `mine`.
3. **Mass envelope violation:**
   - `drone_electronic` with `mass_kg >= 15` or `mass_kg <= 0`
   - `golem_hauler` with `mass_kg < 20` or `mass_kg > 80`
   - `golem_sentinel` with `mass_kg < 200` or `mass_kg > 500`
   - `golem_vault` with `mass_kg < 1000` or `mass_kg > 3000`
4. **Tier/material mismatch:** `tier == "drone_electronic"` with local masonry material (`limestone`, `basalt`, `sic_ceramic`), or `tier == "golem_local"` claiming `electronics_composite` as its primary chassis material.
5. **Drone heavy-labor misuse:** Assigning `drone_electronic` to `mine`, bulk `haul`, or frontline `fight`.
6. **Batch RTS queue:** Submitting multi-unit macro production rallies, box-select formation commands, or looping auto-build queues that bypass discrete physical fabrication.
7. **Hauler cargo overload:** `cargo_mass_kg > max_cargo_kg` or assigning `golem_hauler` to heavy-class defense roles restricted to `golem_sentinel` / `golem_vault`.

## 7. Verification Checklist (For Independent Verifier)

When verifying `DT-SUMMON-SQUAD-CAP-01`, confirm all of the following on this file:

- [ ] Active roaming cap is explicitly `1-3` units (`active_roaming_cap = 3`), with explicit prohibition against full RTS play.
- [ ] All five autonomous loops (`mine`, `haul`, `scout`, `fight`, `repair`) are named, mapped to permitted classes, and given terminal/abort conditions.
- [ ] Both hardware tiers are differentiated: scarce electronic drones (`<5-15 kg`) vs locally built limestone/basalt/SiC-ceramic golems.
- [ ] All three golem mass classes match exact ticket envelopes: `20-80 kg` haulers, `200-500 kg` sentinels, `1,000-3,000 kg` stationary vault-class.
- [ ] Illegal-combo guardrails reject cap overflow, roaming vault-class, mass-band violations, tier/material mismatch, drone heavy labor, and RTS batch queues.
- [ ] Repo hygiene clean: zero banned separator characters (`U+2013`, `U+2014`, `U+00B7`), zero Drive IDs, zero absolute sandbox paths, zero hardcoded active commit SHAs, zero visual/audio asset contracts.
