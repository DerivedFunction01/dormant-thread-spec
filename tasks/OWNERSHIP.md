# Ownership

Owns the canonical task files, one folder per task, each folder named for the work and holding one TASK.md in the fixed field form. Cadence intent lives in each TASK.md; spacing, harness identifiers, and bootstrap text live only in bindings/gemini/. The generated index of these tasks stands at exports/tasks-index.json, built by tools/tasks_index.py.

Owns `SHARED-CONTRACT.md` in this directory: the single owner of the transport, governance, and hardened flat intake block shared by all seven task bodies (ADR-013). Each TASK.md cites it by the pointer line and carries no inline copy; a second writable copy of the block, in any body, is a defect. The block's data form stands in bindings/gemini/schedule-config.json (`intake_contract`), which governs where the two differ.
