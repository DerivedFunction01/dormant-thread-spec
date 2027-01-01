# ADR-023: The founding-gate strike completed on the binding faces; the manufactured-wait checker's scope cured

## Basis

- ADR-019 struck the founding gate and recorded the pause and actuation clauses as removed from every living face that carried them. Its removal list did not name the binding faces. The seven bootstrap prompts in `bindings/gemini/schedule-config.json` still ordered each role to stay PAUSED_AWAITING_FOUNDING_GATE while any founding gate item remains open, and one item (BEGIN-05) stands permanently open as ordinary ledger work, so the live dispatch payload paused everything, indefinitely. The generated export at `bindings/gemini/export.json` carried the same orders together with the pre-strike task bodies.
- The manufactured-wait checker (L-32, `tools/gate/check_no_pause_enums.py`) exempted the founding-gate token by name on every surface and never scanned `bindings/` at all, so the living pause orders stood inside its exemption and outside its scope at once.
- A blind challenge pass over a gapped snapshot (2027-01-01) convicted both defects from the tree. ADR-019's removal claim therefore did not hold for the tree's dispatch-facing surfaces when it landed.

## Decision

- The pause order is struck from the seven bootstrap prompts in `bindings/gemini/schedule-config.json`, in ADR-019's form: the closed-gate verification clause and the pause order leave together. The generated surfaces are regenerated through their own tool (`tools/tasks_index.py`): `bindings/gemini/export.json` now carries the cured prompts and the current canonical task bodies, and `exports/tasks-index.json` carries the current body hashes.
- L-32's governed operative surfaces include `bindings/**/*.json`. The founding-gate token's exemption narrows to the token standing alone as a whole string value, a state value rather than an instruction; embedded in operative instruction text, the token is a pause order on a struck gate and is convicted. ADR-019's statement that the token keeps its vocabulary place in the checker stands under this form.
- ADR-019's removal claim is corrected in scope: the strike is complete on the binding faces as of this record, not as of ADR-019. ADR-019 itself stands unedited, as decision records do.

## Consequences

- No repo surface orders a pause on a founding-gate item. The checklist at `checklists/founding-gate.md` stands as the founding record and binds nothing, on every face the tree carries.
- A schedule standing paused on the harness's own surface remains the owner's to lift (ADR-015, ADR-019). Schedule status is not repo content; nothing in this record changes any schedule's state, cadence, or trigger.
- A pause order of this form re-enters the binding faces only by a new decision record naming the owner ruling that adopts it, on the same terms ADR-019 set for the gate itself.
