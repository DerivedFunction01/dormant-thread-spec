# GOV-B27: Six-Perspective Cohesion Matrix (Side-by-Side Branch Comparison)

Owner ticket: `GOV-B27` (`unchallenged_dimension`, `unrated` awaiting triage). Status: `implemented_unverified`.
Target landing: `pillar_breadth_audit` perspective matrix amendment (Doc B section 3).

## Six-Perspective Matrix Form

| Perspective Axis | Baseline Branch | Candidate Branch | Verdict |
| --- | --- | --- | --- |
| Narrative & Tone | Recorded | Recorded | `PASS` / `DRIFT` / `BLOCK` |
| Mechanics & Loop | Recorded | Recorded | `PASS` / `DRIFT` / `BLOCK` |
| World & Lore Parity | Recorded | Recorded | `PASS` / `DRIFT` / `BLOCK` |
| Pacing & Economy | Recorded | Recorded | `PASS` / `DRIFT` / `BLOCK` |
| Player Agency & Readability | Recorded | Recorded | `PASS` / `DRIFT` / `BLOCK` |
| Technical & Spec Integrity | Recorded | Recorded | `PASS` / `DRIFT` / `BLOCK` |

## Invariants

- All six perspective rows MUST be populated side-by-side; no composite average may substitute for a per-perspective row verdict.
- Any row graded `BLOCK` halts promotion until remediated and re-challenged independently.
