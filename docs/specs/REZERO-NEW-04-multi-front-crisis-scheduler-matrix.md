# REZERO-NEW-04: Simultaneous Multi-Front Time-Window Crises and Scheduling Tradeoffs

Owner ticket: `REZERO-NEW-04` (P0, 4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Cross-references: `WORLD-SIM-MORTALITY-01`, `sim/dt_sim_validator.py`, `docs/lanes/LANE-K-NARRATIVE-BRANCHES-ENDINGS.md`, `docs/lanes/LANE-J-COMBAT-STEALTH-DETECTION.md`.

## Orthogonal Axes and Exact Member Enums

- `crisis_overlap_topology`: `TWO_SITE_HARD_FORK`, `THREE_FRONT_TRIANGLE`, `STAGGERED_CASCADE`, `FALSE_ALARM_DECOY`
- `transit_margin_band`: `SAFE_BUFFER`, `ZERO_SLACK_COMMIT`, `ARRIVE_MID_COLLAPSE`, `UNREACHABLE_POST_BREACH`
- `delegation_mode`: `SOLO_COMMIT`, `SUBAGENT_SPLIT`, `ALLY_PROXY_RISK`, `ABANDON_AND_FORTIFY`
- `unresolved_front_outcome`: `CONTAINED_DELAY`, `INFRA_DAMAGE`, `CIVILIAN_DISPLACEMENT`, `PERMANENT_CASUALTY`

## Illegal-Combo Guardrails

- `SOLO_COMMIT` cannot resolve `THREE_FRONT_TRIANGLE` with `ZERO_SLACK_COMMIT` and produce zero `unresolved_front_outcome` damage.
- `UNREACHABLE_POST_BREACH` cannot yield `SAFE_BUFFER` arrival bonus flags.
- `FALSE_ALARM_DECOY` MUST drain real transit ticks and push concurrent real fronts into `ARRIVE_MID_COLLAPSE` or `UNREACHABLE_POST_BREACH`.

## Multi-Front Scheduling Tradeoff Matrix (Anti-Collapse Baseline)

| `crisis_overlap_topology` | `transit_margin_band` | `delegation_mode` | `unresolved_front_outcome` | Scheduler Rule |
| --- | --- | --- | --- | --- |
| `TWO_SITE_HARD_FORK` | `SAFE_BUFFER` | `SUBAGENT_SPLIT` | `CONTAINED_DELAY` | Splits compute/carry to bound secondary front |
| `THREE_FRONT_TRIANGLE` | `ZERO_SLACK_COMMIT` | `SOLO_COMMIT` | `PERMANENT_CASUALTY` | Rejects zero-cost solo sweep across 3 fronts |
| `STAGGERED_CASCADE` | `ARRIVE_MID_COLLAPSE` | `ALLY_PROXY_RISK` | `INFRA_DAMAGE` | Trades ally safety against unresolved escalation |
| `FALSE_ALARM_DECOY` | `UNREACHABLE_POST_BREACH` | `ABANDON_AND_FORTIFY` | `CIVILIAN_DISPLACEMENT` | Drains real travel ticks; zero bonus flag |
