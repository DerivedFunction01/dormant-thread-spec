# ADR-016: Steering rank binds dispatch priority; the overlay roles' hours stand on the harness surface

## Decision

Two rulings land in this act.

Steering rank. A rank exists on the steering axis, and its form is binding, because the overlay was commissioned so the loop does not stall and stop: a steering role whose directives the dispatch may ignore recreates the stall the overlay exists to cure. The rank:

- `tasks/meta-audit/` ranks first on the steering axis. Its steering directives bind the Manager's dispatch priority. A directive is a ledger record, proposed through `ledger/ledger.py` and routed to the Manager (owner: manager), carrying a directive object (target, act, basis). The Manager's intake consumes a standing directive as priority inside the dispatch precedence declared in `loop/config.json`: the directed ticket is dispatched before undirected tickets of the same tier. A directive moves no ticket across tiers and makes no ineligible ticket eligible. A deviation from a standing directive is recorded in the ledger by the Manager in the same act, naming the directive, the directed ticket, and the reason.
- `tasks/builder-arbitrator/` ranks under meta-audit's steering and holds authority over the extra builder pool within the bounds declared in `loop/config.json`: its sizing and assignment decisions are recorded in the ledger and stand as the pool's standing state, and the builders execute under the standing assignments.
- The dispatch block of `loop/config.json` declares the steering input (`dispatch.steering`); the precedence tiers themselves stand unchanged in their order.

Invariants the rank does not cross:

- Verification closure belongs solely to `tasks/verifier/`. Closure is a separate axis, not a rank position; the steering rank gives meta-audit no closure, no transition, and no ticket-state change. The linear order that places meta_audit above verifier is not the codified form, because it misstates that axis.
- The founding gate binds every rank: no steering directive actuates while a founding-gate item stands open.
- Schedule creation, activation, and retirement remain the owner's class on the harness's surface; no rank in this repo touches them.

Hours. The overlay roles' cadence hours and spacing are harness-side facts and do not stand in this repo as role content, in the same class as schedule status under ADR-015. The three overlay task files state their charge without their hours, their Trigger lines pointing at the harness's schedule surface, and `loop/config.json` declares no cadence for the three overlay role keys. The determination behind the config form: the ledger's owner validation resolves a pull on the role key alone (`ledger/ledger.py ready` reads the config's role keys and never reads a cadence value), so no cadence declaration is load-bearing for a pull, and all three overlay pulls were executed and resolve on the cured config. The one consumer that required a cadence for every role, the schedule inventory generator, is cured at the generator in this act: a role declaring no cadence is printed with the pointer, and its wakes stand outside the inventory's balance figures, which recompute from the cadence declarations standing in the config. The arbitrator's sizing bounds and meta-audit's audit bounds (flag and escalation thresholds) are role substance, not the hours set, and stand as codified. The standing seven roles' task files and config entries are untouched.

## Basis

Owner ruling, 2026-12-31: a ranking exists where it makes sense, because the overlay was asked for so the loop does not just stop; it is supposed to self-improve. In the same ruling, the hours set for the overlay roles is Gemini-specific and does not stand in-repo as role content. This act disposes of conflicts C-1 and C-2 from the role-codification record (CODIFY-ROLES-REPORT.md): C-1, meta-audit's claimed rank, codified advisory-only in that act, is cured by the steering-axis form above; C-2, builder_arbitrator's claimed scaling authority, is cured by the pool-authority form above. The linear order in Gemini's document (meta_audit above verifier) is not adopted, for the axis reason stated in the Decision.

## Consequences

- The codification act's governed forms for meta-audit and builder-arbitrator (directives as priority recommendations the dispatch may consume; sizing decisions taking effect only through the standing schedules) are superseded by this record and are restated in the task bodies and in `tasks/SHARED-CONTRACT.md` in this act.
- Tickets CODIFY-C1 and CODIFY-C2 close on this act.
- A directive recorded in any other form, a Manager dispatch that deviates from a standing directive without the recorded reason, or hours standing as role content for an overlay role in a task file or in the loop config, is a defect against this record.
- The inventory's balance figures now cover the roles whose cadences stand in the config; the overlay roles' wakes stand outside them, stated on the generated inventory's face.
