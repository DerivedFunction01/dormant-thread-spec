# Ownership

Read-only. Holds three evidence classes and nothing else. Working material never lands here.

- The correction register: the predecessor's challenge and correction log, imported whole from the freeze as `CHALLENGE-LOG.md`, the register's full source. Its live successor form is the defect ledger (`ledger/defects.jsonl`); findings that are still open live there as rows, and this file stands as the source they were derived from. The Gemini side's 14-row form of that successor ledger is a merge-side artefact: it lands with the authorized merge under the reconciliation resolutions, and until then this file and the repo's own ledger are the register's standing forms.
- Frozen checkpoints: predecessor checkpoint artefacts admitted by name under the conversion plan.
- Dated governance records: predecessor records whose facts are historical at filing (deadlines, hard stops, setup rulings), one file per record under its date. A dated governance record is evidence: it may be cited from the loop design record and from contract prose as provenance for a pause, a bound, or a ruling, and it is never entered as configuration and never read as a present-tense fact.

Owner: Manager. A file enters only under one of the three classes, in the act that names its class; anything else is working material and belongs in its own home.

Single archive policy (ADR-018): this directory and `AGENTS.md` carry the sole governing archive policy for the repo. The predecessor zero-deletion parallel-copy policy is not preserved as a living repo rule; history lives in git, and only the three read-only evidence classes above enter `archive/`.
