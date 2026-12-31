# Ownership

Owns the canonical task files, one folder per task, each folder named for the work and holding one TASK.md in the fixed field form. Cadence intent lives in each TASK.md; spacing, harness identifiers, and bootstrap text live only in bindings/gemini/. The generated index of these tasks stands at exports/tasks-index.json, built by tools/tasks_index.py.

The field form carries no status field. Schedule status is not repo content: it drifts between the harness's task surface and this repo, so its single home is the harness's own task surface (for the Gemini binding, Gemini's schedule files on Drive). No file in this repo states a task's schedule status, the generated index carries none, and a future seat does not re-add the field here.

Owns `SHARED-CONTRACT.md` in this directory: the single owner of the transport, governance, and hardened flat intake block shared by every task body (ADR-013). Each TASK.md cites it by the pointer line and carries no inline copy; a second writable copy of the block, in any body, is a defect. The block's data form stands in bindings/gemini/schedule-config.json (`intake_contract`), which governs where the two differ.
