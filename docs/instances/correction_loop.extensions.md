# correction_loop: instance extensions (derived view)

Re-based against `skills/review/correction_loop/SKILL.md` (SHA-256 `4011583e626657c0062df11c2a7f7da25741dc7d56cb1dba7540190f7c9e9858`). Ticket: `UNBLOCK-INST-03`. Note: `tools/instance_check.py` is not bundled in this repo; view generated directly from `docs/instances/correction_loop.json` pending independent verifier replay.

## Dormant Thread severity weights, blocker-age bound, recurrence trigger, and repo ledger register root

Kind: declare
Anchor module: SKILL.md
Anchor item: register-accounting-computed-from-rows
Sentinel: The register's accounting is computed from its rows, never narrated:
Basis: ledger/defects.jsonl, ledger/STATUS.md via ledger/ledger.py, and tasks/SHARED-CONTRACT.md
Ticket: UNBLOCK-INST-03
State: active (implemented-unverified)
Candidate core matches: SKILL.md:23

## Dormant Thread SYNC-LAG and PRIORITY-INVERSION bounded-blocker starvation hard gates

Kind: augment-item
Anchor module: SKILL.md
Anchor item: blockers-gate-the-round
Sentinel: Blockers gate the round.
Basis: tasks/SHARED-CONTRACT.md and ledger/defects.jsonl active blocker SLA
Ticket: UNBLOCK-INST-03
State: active (implemented-unverified)
Candidate core matches: SKILL.md:25

## Dormant Thread contradiction-sweep anchors and read-only legacy archive boundary

Kind: augment-item
Anchor module: SKILL.md
Anchor item: closures-stand-against-contradiction
Sentinel: Closures stand against contradiction, swept before they settle.
Basis: tasks/SHARED-CONTRACT.md, ledger/defects.jsonl, and sim/dormant_thread_ssot.py
Ticket: UNBLOCK-INST-03
State: active (implemented-unverified)
Candidate core matches: SKILL.md:24
