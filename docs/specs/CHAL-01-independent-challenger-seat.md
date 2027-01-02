# CHAL-01: Independent Challenger Seat Assignment Contract

Owner ticket: `CHAL-01` (`missing_component`, `unrated` awaiting triage). Status: `implemented_unverified`.
Source: `loop-shape challenge 2027-01-01, F-03`.

## Challenger Seat Requirements

| Challenge Route | Producer / Maintainer | Required Independent Seat | Separation Rule |
| --- | --- | --- | --- |
| Dimension registers | Register maintainer | `reviewer` / `meta_audit` (clean context) | Challenger session MUST NOT equal producer session |
| Seed register | Seed author | `reviewer` / `meta_audit` (clean context) | Read-only review; zero edits to target seed file |
| Completeness map | Coverage maintainer | `reviewer` / `meta_audit` (clean context) | Independent recompute of every cited row count |

## Invariants

- No producer or maintainer may self-sign off a challenge route requiring an independent challenger.
- Every challenge verdict MUST record `challenger_role` and `challenger_session_id` distinct from `producer_session_id`.
