# Seed Draw

## Purpose and when to use

- Use when the loop must decide whether to draw a new seed reference, under the draw policy in `docs/expansion.md`.
- Do not use to extract from a seed already held (extraction is content work recorded in the seed register), to price a bundle (that is `combination_pricing`), or as a substitute for extracting remainders already held.
- Owner role: Manager.

## Governing rules

- Temporal contract: continuous.
- Every decision is a recorded event in the seed register: a draw carries its draw reason, a refusal carries its no-draw reason. The reason vocabularies are owned in `enums/vocabularies.json`; this skill points at that owner and restates no value from it.
- Remainders are computed from the seed register, never estimated. A seed named anywhere in the repo but absent from the register fails the gate.
- A draw on a self-generated seed is recorded as one in its draw event, and self-generated material never counts toward a diversity-stretching pass or a saturation claim, per `docs/expansion.md`.

## Inputs

- Coverage grid state, seed register remainders, the drawn-but-unextracted count, and class state.

## Procedure

- Rotation: draw decisions are taken at round open and whenever a dispatch names a grid cell or seed remainder it fills, in dispatch precedence order per `docs/lifecycle.md`.
- Stopping: a decision ends when its event, a draw with its reason or a refusal with its reason, stands recorded in the seed register; no decision stands on prose alone.

1. **Read the state.** Take the coverage grid state, the register remainders computed from the register, the drawn-but-unextracted count against its declared bound in loop config, and the class state.
2. **Test the draw conditions.** Apply the draw and do-not-draw conditions in `docs/expansion.md` to the named cell and class.
3. **Record the event.** Record a draw event with its `draw_reason`, or a refusal with its `no_draw_reason`, in the seed register, with the seed's provenance class carried on the row.

## Outputs

- A draw event with a `draw_reason`, or a refusal with a `no_draw_reason`, recorded in the seed register.

## Verification

- Recompute the remainders from the register and confirm the recorded event matches the state that decided it: the cell, the remainder, and the drawn-but-unextracted count at decision time.
- A draw whose reason the recorded state does not support, or a decision with no register event, fails verification.

## Anti-patterns

- Drawing a new seed while an unextracted remainder already covers the cell.
- Estimating a remainder instead of computing it from the register.
- Recording the decision in a lane file or round record instead of the seed register.
