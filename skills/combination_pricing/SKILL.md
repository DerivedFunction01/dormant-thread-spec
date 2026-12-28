# Combination Pricing

## Purpose and when to use

- Use when a candidate bundle must be priced against the corpus before dispatch, per the priced-in-combination contract in `docs/expansion.md`.
- Do not use to price a change to the rules themselves: a rule change is priced, if at all, as a judgment-class figure through the amendment gate, never through this form.
- Owner role: Manager, for pricing; Verifier, for scoring.

## Governing rules

- Temporal contract: continuous.
- The price is computed over the bundle the candidate lands with and the corpus it lands in, never per item in isolation. Connectivity delta is computed on the whole graph before and after the bundle.
- Every figure in the record is marked computed or judgment-class. Bridge value is judgment-class always, behind a named judge and a falsification quota.
- No single scalar stands as the bundle's price.
- Additivity is a tested property of the specific bundle, never a default. A dominated set is selectable only with a recorded reason.
- The figures are ledger fields, fixed at pricing time; later recomputation does not rewrite them.
- Divergence is kept and differentiated: both branches of a fork persist, each carrying its declared strengths-and-weaknesses profile against the other, per `docs/expansion.md`.

## Inputs

- The candidate bundle, the graph before state, coverage grids, and dimension registers.

## Procedure

- Rotation: every candidate bundle awaiting dispatch is priced before its dispatch is computed, in dispatch precedence order per `docs/lifecycle.md`.
- Stopping: a pricing ends when the priced bundle record stands in the round ledger with every figure marked, its judge and quota named where a figure is judgment-class, and no figure left to later recomputation.

1. **Take the before state.** Record the graph before state, the coverage grids, and the dimension registers the bundle touches.
2. **Compute the figures.** Compute coverage gain and whole-graph connectivity delta from the before and after states; assess bridge value as a judgment-class figure behind a named judge and falsification quota; assess divergence differentiation from the branches' declared profiles.
3. **Test additivity.** Test whether the bundle's value is the sum its items suggest; record a positively valued item lowering the bundle's value where the test shows it.
4. **Write the record.** Write the priced bundle record in the round ledger alongside the dispatch it prices, every figure marked computed or judgment-class and fixed at pricing time.

## Outputs

- A priced bundle record, owned in the round ledger alongside the dispatch it prices, that the Manager dispatches from and the Verifier scores against.

## Verification

- The Verifier scores the landed bundle against the record: the figures recompute from the before state, the judgment-class figures carry their named judge and quota, and no figure in the record has been rewritten after pricing time.
- A record presenting bridge value as computed, or collapsing the price to a single scalar, fails verification.

## Anti-patterns

- Pricing items one at a time and summing the prices.
- Presenting a judgment-class figure as computed.
- Rewriting a priced figure after later recomputation instead of recording the difference as a new finding.
- Discarding a dominated or diverging branch without its recorded reason or profile.
