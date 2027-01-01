# ADR-022: The headless suite is a gate leg

## Basis

- The gate never invoked the headless suite (`tools/gate/run_all_headless_checks.py`, 21 read-only checks), so its results stood outside the gate's verdict while the gate exited 0. An owner-commissioned review named this a gate conformance defect.
- The wiring was previously held under ticket CAND7A42-01, whose disposition was that the wiring lands only with cures for the surfaces the suite convicts. Those cures now stand: the slice evaluation's exploration budget escalates to completion, so the RC-SLICE-04 seam count is evidence rather than a truncation artifact; the slice-integrity probe's banned set is aligned to the canonical-form rule it enforces, ending its false pipe conviction; and the entity-uniqueness leg of the suite is read-only, so the suite's zero-mutation form holds. The suite reads 21 of 21, exit 0, at the tip this record lands on.
- The gate's own test surface already names the leg's identifier, GATE-HEADLESS, in its tolerated-blocking set; the leg's form was anticipated and unbuilt.

## Decision

- `tools/gate/check.py` invokes the headless suite as a blocking subprocess leg, GATE-HEADLESS, in the same form as GATE-GRAPH and GATE-SSOT: a nonzero exit from the suite is a blocking finding under that identifier.
- CAND7A42-01 stands open for its remaining component only: the GATE-INST ratchet, whose parameters (`--max-orphaned`, `--max-overridden`) stand in the gate's CLI as inert residue retained for invocation compatibility. The ratchet itself is unbuilt; building it against the standing instance state is that ticket's remaining act, and nothing in this record declares it enforced.

## Consequences

- A regression in any of the suite's 21 checks now blocks the gate, on both sides' runs.
- The genuine INV-L3 seam the suite's regression case counts stands ticketed as SEAM-S02-S06-INV-L3; the suite passes with the seam counted inside the case's standing bound, and that bound is unchanged by this record.
