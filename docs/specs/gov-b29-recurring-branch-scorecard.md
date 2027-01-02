# GOV-B29: Recurring Branch Cohesion Scorecard

**Ticket:** GOV-B29
**Lane:** world_merger
**Status:** implemented_unverified
**Base Commit:** 56ce2d48e23ef9d810aea494e4c34a76fd6c94f5

## Purpose

Establish a recurring branch scorecard executed at each periodic merge pass so every active candidate branch is evaluated per cohesion axis prior to merge selection. This complements GOV-B27 (six-perspective cohesion matrix pass form) and GOV-B30 (non-averaging niche-fitness separation).

## Scorecard Cadence and Trigger

- Run at every scheduled merge pass before promoting any active branch onto `master`.
- One scorecard entry is emitted per active branch per pass, keyed by `(pass_id, branch_ref)`.
- Stale scorecards from an earlier commit SHA are invalid for merge decisions after new commits land on the candidate branch.

## Required Scorecard Schema

Each branch scorecard record must include:

- `pass_id` (unique identifier for the periodic merge pass)
- `branch_ref` (branch name and exact head commit SHA evaluated)
- `evaluated_at` (ISO-8601 timestamp with timezone offset)
- `axis_scores` (object mapping each of the six GOV-B27 cohesion axes to an explicit status: `pass`, `conditional`, or `block`)
- `blocking_axes` (list of axis names currently marked `block`; must be empty to merge)
- `regression_count` (integer count of validators or checks regressing relative to the base commit)
- `merge_decision` (`promote`, `hold`, `split_follow_up`, or `retire`)
- `decision_rationale` (short cited explanation naming exact evidence paths)

## Merge Decision Gate

- `promote` is permitted only when `blocking_axes` is empty, `regression_count == 0`, and all six GOV-B27 axes have an explicit recorded status.
- Any single axis marked `block` forces `hold` or `split_follow_up` regardless of the remaining five axes.
- Axis statuses are never averaged or converted to a single composite mean score.

## Verification Notes

- Spec-level deliverable only; ledger row `GOV-B29` advances to `implemented_unverified` pending independent `verifier` audit.
