# REZERO-NEW-04: Simultaneous Multi-Front Time-Window Crises and Scheduling Tradeoffs

Owner ticket: `REZERO-NEW-04` (4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Priority: `P0` (`blocking`, wave 1). Seed: `Re:Zero`. Dependencies: `WORLD-SIM-MORTALITY-01`.
Anchors: `docs/lanes/LANE-K-NARRATIVE-BRANCHES-ENDINGS.md:1162`, `docs/lanes/LANE-J-COMBAT-STEALTH-DETECTION.md:546`, `sim/dt_sim_validator.py:1`.
Lanes: `systems`, `narrative`, `sim_harness`.

## Orthogonal Axes and Exact Member Enums

- `crisis_overlap_topology`: `TWO_SITE_HARD_FORK`, `THREE_FRONT_TRIANGLE`, `STAGGERED_CASCADE`, `FALSE_ALARM_DECOY`
- `transit_margin_band`: `SAFE_BUFFER`, `ZERO_SLACK_COMMIT`, `ARRIVE_MID_COLLAPSE`, `UNREACHABLE_POST_BREACH`
- `delegation_mode`: `SOLO_COMMIT`, `SUBAGENT_SPLIT`, `ALLY_PROXY_RISK`, `ABANDON_AND_FORTIFY`
- `unresolved_front_outcome`: `CONTAINED_DELAY`, `INFRA_DAMAGE`, `CIVILIAN_DISPLACEMENT`, `PERMANENT_CASUALTY`

## Multi-Front Scheduler Contract

Each scheduled crisis front evaluates deterministically from:

- `front_id`: unique site or incident identifier
- `crisis_overlap_topology`: enum value from `crisis_overlap_topology`
- `window_open_tick`: non-negative integer tick when the crisis opens
- `window_expiry_tick`: integer tick when the crisis reaches breach (`> window_open_tick`)
- `travel_distance`: non-negative distance from current protagonist position
- `transit_speed`: strictly positive movement rate (`> 0`)
- `computed_arrival_tick`: `current_tick + ceil(travel_distance / transit_speed)`
- `transit_margin_band`: derived from `window_expiry_tick - computed_arrival_tick`
- `delegation_mode`: enum value from `delegation_mode`
- `unresolved_front_outcome`: enum value from `unresolved_front_outcome` for every unvisited or under-staffed front
- `is_decoy`: boolean flag (when `true`, visiting consumes real travel ticks without clearing a concurrent real front)

## Cross-Effects

- `crisis_overlap_topology x transit_margin_band` computes strict reachability sets that block impossible solo sweeps.
- `SUBAGENT_SPLIT` reduces main-body compute/carry capacity on the primary front while bounding the secondary front to `CONTAINED_DELAY` or `INFRA_DAMAGE`.
- `FALSE_ALARM_DECOY` consumes transit ticks and pushes a real concurrent front into `ARRIVE_MID_COLLAPSE` or `UNREACHABLE_POST_BREACH`.

## Illegal-Combo Guardrails

- `SOLO_COMMIT` cannot resolve `THREE_FRONT_TRIANGLE` with `ZERO_SLACK_COMMIT` and produce zero `unresolved_front_outcome` damage.
- `UNREACHABLE_POST_BREACH` cannot yield `SAFE_BUFFER` arrival bonus flags.

## Crisis Scheduling Tradeoff Matrix (Anti-Collapse Baseline)

| `crisis_overlap_topology` | `transit_margin_band` | `delegation_mode` | Arrival / Capacity Tradeoff | Required `unresolved_front_outcome` | Downstream World Effect |
| --- | --- | --- | --- | --- | --- |
| `TWO_SITE_HARD_FORK` | `ZERO_SLACK_COMMIT` | `SOLO_COMMIT` | Full primary capacity; secondary misses window | `INFRA_DAMAGE` | Primary stabilized; secondary loses infrastructure |
| `TWO_SITE_HARD_FORK` | `SAFE_BUFFER` | `SUBAGENT_SPLIT` | Reduced primary compute/carry; secondary delayed | `CONTAINED_DELAY` | Both fronts bounded; zero breach fatality |
| `THREE_FRONT_TRIANGLE` | `ZERO_SLACK_COMMIT` | `SOLO_COMMIT` | Impossible solo sweep of all three sites | `PERMANENT_CASUALTY` | Unvisited front escalates monotonically to breach |
| `THREE_FRONT_TRIANGLE` | `ARRIVE_MID_COLLAPSE` | `ALLY_PROXY_RISK` | Ally dispatched to second front under hazard | `CIVILIAN_DISPLACEMENT` | Third front displaces population; ally risk logged |
| `STAGGERED_CASCADE` | `SAFE_BUFFER` | `SUBAGENT_SPLIT` | Split team slows primary; absorbs cascade lag | `INFRA_DAMAGE` | Secondary damaged; primary stays inside window |
| `STAGGERED_CASCADE` | `UNREACHABLE_POST_BREACH` | `ABANDON_AND_FORTIFY` | Concedes breached site; saves fortification stock | `CIVILIAN_DISPLACEMENT` | Zero `SAFE_BUFFER` bonus; evacuee strain added |
| `FALSE_ALARM_DECOY` | `ARRIVE_MID_COLLAPSE` | `SOLO_COMMIT` | Decoy drains real travel ticks before pivot | `INFRA_DAMAGE` | Real concurrent front degraded mid-collapse |
| `FALSE_ALARM_DECOY` | `UNREACHABLE_POST_BREACH` | `SOLO_COMMIT` | Decoy consumes entire window of real front | `PERMANENT_CASUALTY` | Real front reaches post-breach casualty outcome |

## Anti-Collapse Rule

Running identical crisis topologies under `SOLO_COMMIT` vs `SUBAGENT_SPLIT` vs `ABANDON_AND_FORTIFY` must produce distinct arrival ticks, casualty counts, and site damage flags; forgiving omniscient teleportation fails the gate.

## Acceptance Criteria and Pre-Code Verification Checks

- Multi-front scheduler evaluates travel distance, transit speed, and window expiry deterministically.
- Delegation modes explicitly trade compute/ally safety against unresolved-front escalation.
- Anti-shallow gate: tick test proves unvisited fronts advance monotonically to damage or casualty outcomes.
- Boundary test rejects zero-cost solo completion of `THREE_FRONT_TRIANGLE`.
- Determinism check confirms `FALSE_ALARM_DECOY` drains real travel ticks.
