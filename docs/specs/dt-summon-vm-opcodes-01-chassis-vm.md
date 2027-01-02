# DT-SUMMON-VM-OPCODES-01: Summoned Chassis VM Opcode Set and Fuel Bounds

Defines the deterministic, bounded bytecode virtual machine executed by summoned chassis templates produced via `DT-GOLEM-REVENG-01` and tracked under `DT-SUMMON-MEMORY-STAKES-01`.

## 1. Bounded Execution Model
- **Deterministic Step Loop**: Each simulation tick executes at most `max_ops_per_tick = 16` instructions before yielding cleanly to the world scheduler.
- **Instruction Fuel (`cycle_fuel`)**: Every opcode deducts integer fuel (`1` for register/logic, `2` for sensor/movement, `4` for actuator/sync). Exhaustion halts the program in `VM_HALT_FUEL` without corrupting chassis state.
- **Fixed Register File**: 8 signed 32-bit integer registers (`R0` through `R7`), 16 read/write scratch slots (`MEM[0..15]`), and 1 program counter (`PC`). Zero dynamic heap allocation.

## 2. Core Opcode Set
- **Control (`NOP`, `JMP`, `JZ`, `JNZ`, `HALT`)**: Bounded forward/backward jumps within program ROM (`len <= 128` instructions). Illegal jump targets trigger `VM_FAULT_BOUNDS`.
- **Arithmetic and Logic (`LOAD_IMM`, `MOV`, `ADD`, `SUB`, `CMP_EQ`, `CMP_LT`)**: Integer-only operations with saturating 32-bit clamping (zero floating-point nondeterminism).
- **Sensors (`SNS_DIST`, `SNS_HEAT`, `SNS_LIGHT`, `SNS_RF`)**: Read-only queries into the local world tick snapshot; never mutate world state directly.
- **Actuators (`ACT_MOVE`, `ACT_HOLD`, `ACT_DROP`, `ACT_SIGNAL`)**: Emits queued intent tokens validated against chassis capability flags and `Option 3 mana-inert` constraints.
- **Sync (`SYNC_TRACE`)**: Appends a bounded checksum delta to `DIVERGED_DELTA` (`DT-SUMMON-MEMORY-STAKES-01`); never writes directly to `CHASSIS_TEMPLATE`.

## 3. Safe-Halt and Fault Handling
- **Fault Codes**: `VM_FAULT_OPCODE`, `VM_FAULT_BOUNDS`, `VM_FAULT_MANA_FORBIDDEN`, `VM_HALT_FUEL`, `VM_HALT_OK`.
- **Fail-Safe Default**: Any fault transitions the chassis to `ACT_HOLD`, preserves last committed `SNAPSHOT_STATE`, and logs the fault code plus `PC` for Rune Bench inspection (`STAGE_VM_RECONSTRUCT`).
