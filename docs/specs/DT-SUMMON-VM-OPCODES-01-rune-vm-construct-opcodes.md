# DT-SUMMON-VM-OPCODES-01: Rune VM Construct/Summon Opcodes and Shared Budget Accounting

Owner ticket: `DT-SUMMON-VM-OPCODES-01` (P1, `systems`, `blocking`). Status: `implemented_unverified`.
Target companion lane: `docs/lanes/LANE-B-RUNE-MAGIC-SPEC.md`.
Cross-references: `DT-SUMMON-SQUAD-CAP-01`, `DT-SUMMON-MEMORY-STAKES-01`, `DT-GOLEM-REVENG-01`.

## Construct and Summon Opcodes

| Opcode | Operands | Semantics | Budget Effect |
| --- | --- | --- | --- |
| `OP_CONSTRUCT_BIND` | `slot_id, chassis_ref, image_id` | Binds a locally built golem chassis to an active squad slot (`1-3` max) | Reserves compute, RAM, and disk slice |
| `OP_CONSTRUCT_TICK` | `slot_id, task_enum` | Advances autonomous loop (`mine`, `haul`, `scout`, `fight`, `repair`) | Deducts per-tick compute and actuator draw |
| `OP_CONSTRUCT_SYNC` | `slot_id, beacon_id` | Writes diverged experiential memory delta to base/beacon storage | Consumes disk I/O and sync tick window |
| `OP_CONSTRUCT_RECALL` | `slot_id, safe_flag` | Orders orderly return/docking and releases squad slot | Frees compute slice upon dock confirm |
| `OP_CONSTRUCT_DESPAWN` | `slot_id` | Halts execution and unloads runtime image without chassis teleport | Frees RAM; chassis stays physically parked |

## Option 3 Mana-Inert Enforcement

- Under Option 3, electronic drones (`<5-15 kg`) and non-rune control logic remain strictly mana-inert: ambient mana fields do not power, boost, or trigger rune opcodes inside mana-inert silicon components.
- Attempting to emit `OP_CONSTRUCT_BIND` onto a mana-inert chassis raises a deterministic `ERR_MANA_INERT_TARGET` fault rather than silently converting the drone into a rune construct.

## Shared Compute, Memory, and Disk Budget Accounting

- All active companions (`1-3` cap) share a single host budget pool for compute cycles, working memory, and persistent snapshot disk space.
- `OP_CONSTRUCT_BIND` MUST reject spawning if remaining headroom falls below the construct's declared minimum slice.
- Blackout/brownout rule: when host power or mana bus collapses below minimum threshold, running constructs enter `SAFE_HALT` in place (`despawn` unloads volatile state only); un-synced experiential memory follows `DT-SUMMON-MEMORY-STAKES-01` permanent-loss rules if the physical core is destroyed.
