# DT-FC-TOO-EARLY-01: `TOO_EARLY_UNPREPPED` Return State and Early-Arrival Branches

Owner ticket: `DT-FC-TOO-EARLY-01` (P1, `systems`, `blocking`). Status: `implemented_unverified`.
Generated export target reference: `exports/storyline/act_2_fc.json` (never hand-edit generated exports; regenerate from canonical owner).
Cross-references: `DA-TIMING-MATRIX-01`, `DT-FC-HUMANOID-COVER-01`, `DT-FC-FAMILIARITY-01`.

## Formal `TOO_EARLY_UNPREPPED` State Definition

- Entry predicate: player arrives at the First Contact rendezvous cell before readiness gates are satisfied (missing disguise integrity, insufficient translator calibration, or uncompleted pre-op burn-in).
- Return transition: `TOO_EARLY_UNPREPPED` returns the player to a staging/preparation window with an explicit readiness deficit checklist rather than silently auto-failing the arc or advancing into broken dialogue.
- Re-entry lock: repeated premature arrivals increment `early_arrival_count` and trigger escalating local suspicion if `observer_tech_familiarity` flags an unexplained entity.

## Readiness-Delay Coupling Matrix

| Deficit Category | Readiness-Delay Effect | Early-Arrival Branch |
| --- | --- | --- |
| Disguise incomplete (`INTACT_DISGUISE` false) | Blocks formal audience; +1 prep cycle | Local guard hold / turn-back (`SUSPICION_ELEVATED`) |
| Translator/archive uncalibrated | Degrades negotiation branch resolution | Misunderstood greeting; diplomatic penalty |
| Unverified pre-op burn-in (`elapsed_time_band` lag) | Companion/golem standby lockout | Forced manual solo entry or delay to base bay |
| Repeat arrival (`early_arrival_count >= 2`) | Heightened local scrutiny window | Early `COVER_BLOWN` probe before formal contact |

## Invariants

- `TOO_EARLY_UNPREPPED` MUST preserve player agency to withdraw, prepare, and re-approach without permanently bricking the First Contact storyline.
- All downstream flags emitted by `TOO_EARLY_UNPREPPED` feed into the canonical owner source that regenerates `exports/storyline/act_2_fc.json`.
