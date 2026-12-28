# ADR-009: Register read forms

## Decision

Every register in this repo declares a read form under `docs/canonical-form.md` rule (l): whole-read, index, slice set, or status surface, with a stated bound past which a generated bounded surface is mandatory and consumers read the surface. The storyline graph's per-node index and per-act slices are generated in the founding merge act (`tools/storyline_index.py`, surfaces at `exports/storyline/`), as the first case. The remaining registers' declarations and bounds stand in rule (l); their bounded surfaces enter the generation register when their generators land, and a surface enters that register only after its generator passes the determinism test the register states.

## Basis

The reconciliation's register read-form check (RECONCILIATION-REPORT, register read-form check) found both trees carrying registers a consumer must cold-read whole, the storyline graph the largest at roughly 202 KB with no index or slice, and the same bounded forms (per-act slices, a schedule status surface, the ledger STATUS surface) already proving the cure inside Gemini's own delta. Resolution R6 of RECONCILIATION-RESOLUTIONS stated this addition for adoption; the founding merge lands it.

## Consequences

Consumers read bounded surfaces where rule (l) declares them; whole reads of a register past its bound, other than by its owner role or the gate, are drift against the declaration. The class and seed registers carry their slice-set obligation from founding, before growth, so the cure is never priced against a large register.
