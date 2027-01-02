# SUBN-NEW-07: Cargo Volume, Container Hierarchy, Volatile Handling and Emergency Jettison Logistics

Owner ticket: `SUBN-NEW-07` (4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Cross-references: `BOTW-NEW-05`, `SUBN-NEW-06`, `assets/coverage/hardware.json`, `assets/coverage/economy.json`, `docs/lanes/LANE-H-CRAFTING-EXPERIMENTATION-RECIPES.md`.

## Orthogonal Axes and Exact Member Enums

- `container_class`: `PERSONAL_POUCH`, `FIELD_PACK_RIG`, `CARGO_CRATE_LOCKED`, `HAZMAT_CRYO_CASE`
- `hazard_class`: `INERT_SOLID`, `FLAMMABLE_VOLATILE`, `CORROSIVE_LEAK`, `RAD_OR_SPORE_ACTIVE`
- `packing_regime`: `OPTIMIZED_BALANCED`, `COMPRESSED_OVERFULL`, `SEGREGATED_HAZMAT`, `DUMP_WEIGHT_TRIM`
- `stowage_state`: `SECURE_RACKED`, `LOOSE_BULK_SHIFT`, `SEAL_DEGRADED`, `JETTISONED_BEACON`

## Illegal-Combo Guardrails

- `COMPRESSED_OVERFULL` may not exceed absolute container volume ceiling without overflow rejection.
- `FLAMMABLE_VOLATILE` in `SEAL_DEGRADED` state cannot sit beside open thermal arcs with zero hazard roll.
- `RAD_OR_SPORE_ACTIVE` payloads cannot be safely stuffed inside a plain `PERSONAL_POUCH`; `DUMP_WEIGHT_TRIM` spawns a recoverable `JETTISONED_BEACON` marker instead of deleting cargo.

## Cargo Volume, Hazard and Jettison Matrix (Anti-Collapse Baseline)

| `container_class` | `hazard_class` | `packing_regime` | `stowage_state` | Logistics Rule |
| --- | --- | --- | --- | --- |
| `PERSONAL_POUCH` | `INERT_SOLID` | `OPTIMIZED_BALANCED` | `SECURE_RACKED` | Within mass/volume envelope; rejects rad/spore |
| `FIELD_PACK_RIG` | `FLAMMABLE_VOLATILE` | `COMPRESSED_OVERFULL` | `SEAL_DEGRADED` | Overflow rejected; thermal hazard roll required |
| `CARGO_CRATE_LOCKED` | `CORROSIVE_LEAK` | `DUMP_WEIGHT_TRIM` | `JETTISONED_BEACON` | Spawns recoverable beacon world marker |
| `HAZMAT_CRYO_CASE` | `RAD_OR_SPORE_ACTIVE` | `SEGREGATED_HAZMAT` | `LOOSE_BULK_SHIFT` | Safe hazmat containment; rack shift warning |
