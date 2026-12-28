# ADR-011: Dispositions for the layout check's three findings at the unblock

## Decision

The layout check over this repo (run from the starter's `tools/layout_check.py` against the registry entry the spec seat landed) stood at three findings. Their dispositions:

- `docs/loop-definition.md` (unaccounted-representation): accounted local home. The loop definition is contract prose, homed under `docs/` by the directory map in `docs/organization.md`; it is not a loop-flow surface (the loop-flow place is `docs/loop-flow.md` alone). The exemption stands recorded in the registry entry's `representation_exemptions`, in the form the other seats use.
- `docs/lanes/LANE-E-HUMAN-PERSONAS-FACTIONS.md` (unaccounted-representation): accounted local home. Lane spec prose stands at `docs/lanes/` under the directory map; the file is world content for Lane E, not a persona set (the personas place is `docs/personas.md` alone, and it states that no settled persona set stands). The exemption stands recorded in the same registry field.
- `docs/instances/regression_cases.json` (instance-form: names no catalogued skill): declared local form, standing in place. The file is the loop's live regression set, bound by name from the instance declarations (the `spec_governance_and_hygiene` declaration naming `regression_cases.json` as the regression file with live file bindings required), from the identifier register, and from the design record's regression-set row. Its offline fixture copy stands at `tests/regression_cases_offline.json`; moving the live set into the fixture home would falsify the live binding. `docs/instances/OWNERSHIP.md` declares it companion data, not an instance extension, and the directory map records the same form. The layout check's mechanical leg enumerates every JSON file in the instance root as a spec; that over-enumeration is carried to the spec seat as a checker finding, not cured from this side by moving live data.

## Basis

The spec seat's discharge of the registry wait (the entry stands in vendored form and the instance checker runs against this repo), this pass's layout check runs (three findings before these dispositions, one after, the remaining one answered by the declared form above), and the local-home accounting in `docs/organization.md`, which stands for both representation files.

## Consequences

The two formerly waiting founding-gate items close on this pass's evidence (the instance checker run with views written, and the re-stamp rehearsal), recorded in `checklists/founding-gate.md` and the ledger. The re-stamp rehearsal's accounting stands in the ledger: four of the six `spec_governance_and_hygiene` entries re-stamped against the current canonical block, two standing overridden under stated dispositions (one under the GOV-A10 ticket, one under the retire-or-re-anchor ticket this pass opened).
