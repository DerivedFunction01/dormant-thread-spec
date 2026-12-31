# ADR-015: Schedule status is not repo content; its home is the harness task surface

## Decision

Schedule status stands in no file in this repo. Its single home is the harness's own task surface (for the Gemini binding, Gemini's schedule files on Drive). The strike covers every surface that carried it:

- The task field form carries no status field (role-codification act on this line; the pointer rule stands in `tasks/OWNERSHIP.md`).
- `bindings/gemini/schedule-config.json` carries no per-schedule status field. The binding remains the one home of schedule identifiers, cadences, and spacing; only the status fields are struck.
- The generated Gemini export (`bindings/gemini/export.json`) carries no `schedule_status`. The generator that mechanically required the binding's status value, `tools/tasks_index.py`, is cured at the generator: the export entry no longer reads or restates a status.
- The schedule inventory generator (`tools/schedule_inventory.py`) emits no status: its pause-authority header, its per-role status line, and its status-bearing heading are struck, and `loop/schedule_inventory.md` is regenerated through it in the status-free form. The tools manifest's note for the generator is restated to match.
- The manufactured-waits checker's face (`tools/gate/check_no_pause_enums.py`) is restated to the standing fact: no schedule-status value stands in the binding config or on any other repo surface. The founding-gate pause direction is governance text, not a schedule status field, and is untouched wherever it stands (task bodies, bootstrap prompts, the founding gate).

Dated records that state a schedule's status as of their date (the founding baseline in `ledger/founding/`) stand as the history they are; this ruling governs living surfaces.

## Basis

Owner ruling, 2026-12-31: schedule status leaves the repo entirely; its single home is Drive, on Gemini's task surface. The codification act applied the ruling to the task files and the tasks index and filed the two remaining surfaces as ticket STATUS-HOME-01; the owner's follow-on commission for that ticket (relayed 2026-12-31) confirms the ruling extends to the binding and inventory faces, and this act executes it.

## Consequences

Any surface that needs a schedule's status reads it from the harness's task surface, never from this repo. A status field reappearing in the binding, a generator template, a generated export, or the inventory is a defect against this record. Ticket STATUS-HOME-01 closes on this act. The binding's identifiers and cadences are unchanged, and no schedule's state was changed by this act: striking the repo's statement of a status is not a schedule change.
