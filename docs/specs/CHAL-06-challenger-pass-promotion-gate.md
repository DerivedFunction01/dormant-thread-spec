# CHAL-06: Challenger Pass & Promotion-Gate Verdict Contract

Owner ticket: `CHAL-06` (`missing_component`, `unrated` awaiting triage). Status: `implemented_unverified`.
Source: `loop-shape challenge 2027-01-01, F-07`.

## Convening & Artifact Schema

| Field | Rule |
| --- | --- |
| Convening role | `meta_audit` opens the challenger pass as a distinct clean-context act before promotion |
| Required verdict artifact | `pass_id`, `target_sha`, `challenger_session_id`, `verdict` (`PASS|HOLD|FAIL`), `blocking_findings` |
| Promotion gate rule | A frozen lane unfreezes only when a signed `PASS` verdict references the exact `target_sha` with `blocking_findings = 0` |

## Invariants

- Absent verdict artifacts keep the promotion gate closed (`HOLD`); no lane may self-clear.
- Every verdict MUST cite live validator exit codes and a `challenger_session_id` distinct from the builder session.
