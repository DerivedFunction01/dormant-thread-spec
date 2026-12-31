# ADR-018: Single archive policy governs the repository

## Decision

One archive policy governs this repository, unifying the rule stated in `AGENTS.md`, `docs/organization.md`, and `archive/OWNERSHIP.md`. The predecessor zero-deletion Drive-backup policy is not preserved as a parallel policy on living repo surfaces.

- History belongs to git: superseded working prose, drafts, and rules are edited in place or removed from living surfaces rather than accumulated as dated addenda, parallel copies, or permanent backups inside the working tree.
- `archive/` is strictly read-only evidence and admits exactly three classes named in `archive/OWNERSHIP.md`: the predecessor correction register, admitted frozen checkpoints, and dated governance records. Every file enters under one of those three classes in the act that names its class; working material and living configuration never enter `archive/`.
- Dated governance records in `archive/` carry provenance only: they may be cited for why a past ruling, pause, or bound existed, and are never entered as configuration or read as present-tense rules.
- Outside the git repository (workspace and transport surfaces), superseded or duplicate artifacts are retired rather than permanently deleted, keeping the repo free of parallel living copies while preserving transport auditability.
- No parallel addenda-merge-ceiling or duplicate zero-deletion rule stands inside living repo specs; any change to these three archive classes requires a new ADR updating `docs/organization.md` and `archive/OWNERSHIP.md` in the same act.

## Basis

Ticket GOV-A10 (converted from a parked conflict by ADR-008) flagged two competing archive policies: the predecessor zero-deletion copy-preservation policy versus the repo's single-owner git-history and read-only `archive/` rule in `AGENTS.md` and `docs/organization.md`. Independent verification on 2026-12-31 returned GOV-A10 to `todo` because no archive policy had landed through the contract change form. This ADR lands that single governing policy and updates the ownership surface in the same act.

## Consequences

- `archive/OWNERSHIP.md` and `AGENTS.md` reference this single governing policy; any surface restating the predecessor zero-deletion policy as a living repo requirement is drift against this record.
- Ticket GOV-A10 transitions to `implemented_unverified` for independent verification by the verifier role (sole closer).
- The addenda-merge-ceiling half of split disposition UNBLOCK-INST-05 now has its governing archive policy landed here for verifier re-check.
