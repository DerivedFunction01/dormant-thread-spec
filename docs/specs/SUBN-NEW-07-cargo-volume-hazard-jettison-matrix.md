# SUBN-NEW-07: Cargo Volume, Container Hierarchy, Volatile Handling and Emergency Jettison Logistics

- Ticket ID: `SUBN-NEW-07`
- Priority: `P2` (`non_blocking`)
- Seed: Subnautica
- Owner Lane: `systems`
- Dependencies: `BOTW-NEW-05` (exertion, encumbrance, shatter), `SUBN-NEW-06` (docking bay cargo rack and beacon persistence)
- Producer Status: `implemented_unverified` (awaiting independent verifier review)
- Scope: Pre-code deterministic specification only. Zero runtime LLM calls, zero visual or audio asset contracts.
- Anchors: `docs/lanes/LANE-H-CRAFTING-EXPERIMENTATION-RECIPES.md:833`, `assets/coverage/hardware.json:1`, `assets/coverage/economy.json:1`

## 1. Orthogonal 4-Axis State Space (256 States)

The cargo volume, container hierarchy, hazard handling, and jettison logistics model defines four orthogonal axes yielding `4 x 4 x 4 x 4 = 256` discrete states per container record:

1. `container_class`:
   - `PERSONAL_POUCH`
   - `FIELD_PACK_RIG`
   - `CARGO_CRATE_LOCKED`
   - `HAZMAT_CRYO_CASE`
2. `hazard_class`:
   - `INERT_SOLID`
   - `FLAMMABLE_VOLATILE`
   - `CORROSIVE_LEAK`
   - `RAD_OR_SPORE_ACTIVE`
3. `packing_regime`:
   - `OPTIMIZED_BALANCED`
   - `COMPRESSED_OVERFULL`
   - `SEGREGATED_HAZMAT`
   - `DUMP_WEIGHT_TRIM`
4. `stowage_state`:
   - `SECURE_RACKED`
   - `LOOSE_BULK_SHIFT`
   - `SEAL_DEGRADED`
   - `JETTISONED_BEACON`

## 2. Container Hierarchy and Schema Contract

Every container node in the nested inventory tree enforces both mass and volume envelopes plus nesting depth and hazard segregation:

- `container_id`: unique container identifier string
- `parent_container_id`: optional parent ID (nesting depth capped deterministically)
- `container_class`: enum from Axis 1
- `hazard_class`: enum from Axis 2
- `packing_regime`: enum from Axis 3
- `stowage_state`: enum from Axis 4
- `max_volume_l`: strict volume ceiling in liters (derived from `container_class`: `PERSONAL_POUCH` < `FIELD_PACK_RIG` < `CARGO_CRATE_LOCKED` / `HAZMAT_CRYO_CASE`)
- `max_mass_kg`: strict mass ceiling in kilograms
- `current_volume_l`: sum of contained item and nested child volumes (must never exceed `max_volume_l` on accepted packs)
- `current_mass_kg`: tare mass plus sum of contained item masses
- `max_nesting_depth`: integer cap (`PERSONAL_POUCH`: `0`, `FIELD_PACK_RIG`: `1`, `CARGO_CRATE_LOCKED`: `2`, `HAZMAT_CRYO_CASE`: `1`)
- `hazard_rating_allowed`: highest `hazard_class` safely contained without active leak/exposure penalty
- `jettison_beacon`: optional `{zone_id, x, y, z, beacon_active, cargo_manifest_hash}` created on `DUMP_WEIGHT_TRIM -> JETTISONED_BEACON`

## 3. Cross-Effects and Deterministic Logistics Rules

1. **Container Class x Hazard Class (`container_class x hazard_class`):**
   - `PERSONAL_POUCH` safely accepts `INERT_SOLID` only; stuffing `RAD_OR_SPORE_ACTIVE` or `CORROSIVE_LEAK` inside `PERSONAL_POUCH` raises a containment-breach hazard flag and applies exposure/degradation ticks.
   - `HAZMAT_CRYO_CASE` safely houses `FLAMMABLE_VOLATILE`, `CORROSIVE_LEAK`, and `RAD_OR_SPORE_ACTIVE` when `stowage_state == SECURE_RACKED` and `packing_regime == SEGREGATED_HAZMAT`.
   - `CARGO_CRATE_LOCKED` provides bulk volume and rack security for `INERT_SOLID` and segregated low-risk cargo.
2. **Volume and Mass Overflow Rejection (`COMPRESSED_OVERFULL`):**
   - Packing requests that would push `current_volume_l > max_volume_l` or exceed `max_nesting_depth` are deterministically rejected with an overflow error; bottomless bags are illegal.
   - `COMPRESSED_OVERFULL` within the hard ceiling increases `LOOSE_BULK_SHIFT` and `SEAL_DEGRADED` risk during hard braking or terrain impacts.
3. **Emergency Jettison Recovery (`DUMP_WEIGHT_TRIM x JETTISONED_BEACON`):**
   - Triggering `DUMP_WEIGHT_TRIM` ejects excess cargo as a persisted `JETTISONED_BEACON` world object carrying `cargo_manifest_hash` and coordinates rather than permanently deleting critical items.
   - Matches beacon persistence semantics established in `SUBN-NEW-06`.

## 4. Illegal-Combo Guardrails

Implementations and validation harnesses must reject the following invalid combinations:

1. `COMPRESSED_OVERFULL` must NOT exceed absolute container `max_volume_l` without returning an overflow rejection.
2. `FLAMMABLE_VOLATILE` in `SEAL_DEGRADED` state must NOT sit adjacent to open thermal arcs with zero hazard roll.
3. `RAD_OR_SPORE_ACTIVE` inside `PERSONAL_POUCH` must NOT report nominal safe containment.
4. `DUMP_WEIGHT_TRIM` must NOT silently erase critical cargo records without spawning a recoverable `JETTISONED_BEACON`.

## 5. Anti-Collapse Baseline Matrix (Representative Rows)

Inventory logistics must enforce both mass and volume envelopes plus hazard segregation rather than bottomless magical bags.

| Container Class | Hazard Class | Packing Regime | Stowage State | Deterministic Outcome |
| --- | --- | --- | --- | --- |
| `PERSONAL_POUCH` | `INERT_SOLID` | `OPTIMIZED_BALANCED` | `SECURE_RACKED` | Clean carry within tight volume and zero-nesting envelope |
| `PERSONAL_POUCH` | `RAD_OR_SPORE_ACTIVE` | `COMPRESSED_OVERFULL` | `SEAL_DEGRADED` | Containment violation flagged; exposure hazard active |
| `FIELD_PACK_RIG` | `INERT_SOLID` | `OPTIMIZED_BALANCED` | `SECURE_RACKED` | Standard field haul; depth `<= 1` nesting allowed |
| `FIELD_PACK_RIG` | `CORROSIVE_LEAK` | `LOOSE_BULK_SHIFT` | `SEAL_DEGRADED` | Leak damages adjacent pack contents and raises mass penalty |
| `CARGO_CRATE_LOCKED` | `INERT_SOLID` | `COMPRESSED_OVERFULL` | `LOOSE_BULK_SHIFT` | Within hard ceiling; shift stress increases during transit |
| `CARGO_CRATE_LOCKED` | `FLAMMABLE_VOLATILE` | `DUMP_WEIGHT_TRIM` | `JETTISONED_BEACON` | Crate ejected with active beacon and manifest hash saved |
| `HAZMAT_CRYO_CASE` | `RAD_OR_SPORE_ACTIVE` | `SEGREGATED_HAZMAT` | `SECURE_RACKED` | Full containment; zero exposure penalty while racked |
| `HAZMAT_CRYO_CASE` | `FLAMMABLE_VOLATILE` | `SEGREGATED_HAZMAT` | `SEAL_DEGRADED` | Degraded seal triggers thermal-arc proximity hazard roll |

## 6. Acceptance Criteria and Verification Checks

- **AC-1:** Container schema enforces `max_volume_l`, `max_mass_kg`, `max_nesting_depth`, and `hazard_class` segregation across all 256 states.
- **AC-2:** Emergency jettison (`DUMP_WEIGHT_TRIM`) spawns recoverable `JETTISONED_BEACON` markers with preserved coordinates and manifest hash.
- **VC-1 (Volume Reject):** Volume test rejects any packing request where `current_volume_l > max_volume_l`.
- **VC-2 (Hazard Flag):** Hazard test flags `RAD_OR_SPORE_ACTIVE` placed inside `PERSONAL_POUCH` as a containment violation.
- **VC-3 (Jettison Recovery):** Recovery test verifies `DUMP_WEIGHT_TRIM` emits a persisted `JETTISONED_BEACON` instead of deleting cargo.
