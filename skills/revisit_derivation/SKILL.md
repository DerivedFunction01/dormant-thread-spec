# Revisit Derivation

## Purpose and when to use

- Use when canonical changes land, and on the staleness cadences loop config declares: this skill derives the revisit queue from those changes and cadences, per the revisits contract in `docs/lifecycle.md`. The queue is derived, never remembered.
- Do not use to close a revisit (a revisit closes by recording the state delta since the last visit, in the ledger), or to dispatch work (dispatch precedence in `docs/lifecycle.md` consumes the queue this skill produces).
- Owner role: Systems.

## Governing rules

- Temporal contract: continuous.
- Every referencing file of a changed canonical fact receives a revisit row. The reference set is the sentinel reference graph of `docs/canonical-form.md`, whose coverage classes that document states; no claim of coverage past those classes stands.
- Staleness cadences add their rows on the cadence loop config declares for each open class; cadence values live in loop config and are restated nowhere in this skill.
- Each row names its triggering change. A row with no trigger is not a derived row and takes no place in the queue.

## Inputs

- The sentinel reference graph, the canonical change set, and loop config cadences.

## Procedure

- Rotation: derivation runs over the full canonical change set at each landing, and over every open class whose staleness cadence has fired, so no referencing file and no stale class is skipped by ordering.
- Stopping: a derivation ends when every referencing file of every changed fact carries its row and every cadence-fired class carries its row, each with its trigger named.

1. **Take the change set.** Read the canonical changes landed since the last derivation.
2. **Walk the references.** For each changed fact, enumerate its referencing files from the sentinel reference graph, within the coverage classes `docs/canonical-form.md` states.
3. **Add cadence rows.** For each open class whose staleness cadence has fired, add its staleness rows.
4. **Write the rows.** Write one revisit row per referencing file and per cadence-fired class to the ledger, each naming its triggering change or its fired cadence.

## Outputs

- Revisit rows in the ledger, each with its triggering change.

## Verification

- Recompute the referencing set from the graph against the change set and compare it to the rows written: a referencing file with no row, or a row whose named trigger is not in the change set or the fired cadences, fails verification.
- A revisit that finds nothing changed closes as a computed result on its row, not as silence, per `docs/lifecycle.md`.

## Anti-patterns

- Carrying the queue in a lane's memory or notes instead of deriving it.
- Writing a row that names no triggering change.
- Claiming reference coverage past the classes `docs/canonical-form.md` states.
