# GOV-B27: Six-Perspective Cohesion Matrix Pass Form

**Ticket:** GOV-B27
**Lane:** world_merger
**Status:** implemented_unverified
**Base Commit:** 56ce2d48e23ef9d810aea494e4c34a76fd6c94f5

## Purpose

Formalize the Doc B section 3 six-perspective cohesion matrix as a structured pass form for side-by-side branch comparison. Each merge pass records a row per perspective and compares candidate branches across shared evidence criteria without collapsing distinct perspectives into a single prose note.

## Required Perspectives (6 Axes)

1. `canon_consistency` (zero contradiction with ratified world facts, timelines, or terminology)
2. `causal_chain` (every consequence maps to an explicit antecedent trigger or rule)
3. `character_agency` (decisions reflect established voice, allegiance, and knowledge boundaries)
4. `spatial_logistics` (travel, occupancy, and physical constraints hold across locations)
5. `mechanical_fit` (interfaces cleanly with declared systems, clocks, and failure states)
6. `reader_clarity` (distinct naming, unambiguous causality, zero unexplained jargon jumps)

## Per-Perspective Branch Comparison Schema

Each pass record uses these fields:

- `pass_id` (unique identifier for the merge review pass)
- `branch_a_ref` (first candidate branch or commit reference)
- `branch_b_ref` (second candidate branch or commit reference)
- `perspective_id` (one of the six canonical perspective identifiers above)
- `branch_a_finding` (concise cited finding for branch A)
- `branch_b_finding` (concise cited finding for branch B)
- `preferred_branch` (`branch_a`, `branch_b`, `tie`, or `needs_rework`)
- `blocking_defect_count` (integer count of blocking contradictions in this perspective)
- `evidence_refs` (list of repo-relative file paths supporting the comparison)

## Pass Rule

- All 6 perspectives must be present before a pass form is complete.
- Any perspective with `blocking_defect_count > 0` blocks merge promotion until resolved or explicitly split into a tracked defect ticket.
- Side-by-side rows keep each perspective separable so a strong score in one axis cannot mask a blocking contradiction in another (aligns with GOV-B30 niche-fitness separation).

## Verification Notes

- Spec-level deliverable only; ledger row `GOV-B27` advances to `implemented_unverified` pending independent `verifier` audit.
