# Content lifecycle

## Two axes: temporal mode and work mode

Every content class carries two independent declarations, stated explicitly wherever either is stated, and never conflated:

- Temporal mode (vocabulary: `enums/vocabularies.json`, `temporal_mode`): `once_and_done` for a class worked to a terminal state, `continuous` for a class with no terminal state.
- Work mode (vocabulary: `enums/vocabularies.json`, `work_mode`): how items in the class are worked; the values are the vocabulary's, pointed at here rather than restated.

Both axes stand on the class's row in the class register (`assets/classes.json`).

## Classes: finite and open

Every content class is declared in the class register as finite or open (its `class_kind`, beside its temporal mode).

- Finite classes (the storyline spine, the endings matrix, a lane's spec) can complete and are managed to completion. Temporal mode `once_and_done`.
- Open classes (NPC backstory, events, towns, worlds, bestiary and flora entries) have no end date by design. They are never marked done. They are managed by coverage targets and revisit state instead of completion. Temporal mode `continuous`.

## Work modes

Each item carries one work mode, from the `work_mode` vocabulary in `enums/vocabularies.json`.

- Bounded: worked once, or for a declared number of passes, then closed completely. It reopens only on a named trigger: a major change that touches it (a canonical fact it references changes, a new dependency is wired in). Never on a schedule. The class's register row names its reopen triggers.
- Parked: built to its declared maturity level (the `maturity` vocabulary in `enums/vocabularies.json`) and parked on purpose, carrying its remaining refinement as priced debt. The class's register row names the debt figure, the interest measure per class (how the cost of leaving the debt unpaid grows, stated in the class's own terms), and the unparking selection rule. A class whose only interest measure is age names no debt: it declares no debt figure and stays under the loop's aging rule (the idle draw's inactivity weight) instead of under a debt form. Parked is not unfinished and not a defect; it is a queue with a selection rule.
- Discovery: its work product is candidate items, what new features or content should exist at all, drawn from the seed register and the coverage grid. It runs as a recurring mode on its declared cadence, not a phase, and each pass produces a validated-or-refuted artifact.
- Augmentation: the item cycles todo to doing to todo with no closing state. Each pass adds or refines and returns the item to todo at a higher recorded maturity. The class carries a staleness date.

Classes in the `discovery` and `augmentation` work modes, and every `continuous` class, have no terminal state and are excluded from exhaustion and saturation claims by construction: no exhaustion or saturation claim is stated over them in any form, and remainder or coverage claims over them carry their pin and staleness date instead.

Items in parked and augmentation carry maturity level, pass count, and last-touched round, computed from the ledger.

## Selection and the idle draw

Dispatch precedence (scheduling definition in `docs/loop-definition.md`):

1. Ready bounded work.
2. Due revisits.
3. Governance acts, in their reserved capacity (the governance dispatch class; see `docs/loop-definition.md` section (d)).
4. Discovery, on its declared cadence.
5. The idle draw: when no bounded work is ready, dispatch never idles while the parked and augmentation pools are non-empty. It draws from them by weighted random draw, the weight rising with time inactive, so the oldest-neglected items surface stochastically and no pool starves. The draw, not a human remembering, is what brings a parked item back for its debt payoff. The weight is a declared heuristic in loop config, stated without bandit authority.

## Revisits

The revisit queue is derived, never remembered.

- Dependency revisit: when a canonical fact changes, every file that references it (the sentinel reference graph of `docs/canonical-form.md`) receives a revisit row in the ledger automatically.
- Staleness revisit: open classes carry a staleness cadence in the loop config.
- A revisit closes by recording the state delta since the last visit, the storyline's own return-state discipline applied to the content itself. A revisit that finds nothing changed says so as a computed result, not as silence.
