# DA-TIMING-MATRIX-01: Canonical `EARLY` / `ON_TIME` / `LATE` / `SOLO` Arrival-Timing Commission Matrix

Owner ticket: `DA-TIMING-MATRIX-01` (P1, `narrative`, `blocking`). Status: `implemented_unverified`.
Target companion files: `data/slices/slice_02_act1_to_act2_transition.json`, `data/slices/slice_03_act2_regional_loops.json`, `assets/coverage/missions.json`.
Cross-references: `DT-FC-TOO-EARLY-01`, `DA-SOLO-GATE-01`, `PREOP-BURN-IN-SIM-01`.

## Arrival-Timing Commission Matrix

| Band | Expiry Window | Unique Commission / Scene | Reward / Unlock | NPC / Faction Mutation |
| --- | --- | --- | --- | --- |
| `EARLY` | Pre-rendezvous through `DAYS` | Settlement-archetype early commissions (bridge repair, grain relay, perimeter sweep) | Early guild goodwill, spare brass/ceramic stock | Locals remain receptive if cover holds (`DT-FC-FAMILIARITY-01`) |
| `ON_TIME` | Active `MONTHS` window | Mid-window NPC roster-fill scenes and joint council briefing | Full multi-faction commission board, companion sync slots | Roster fills with named leads; balanced faction trust |
| `LATE` | Post-peak / `YEARS` drift | Playable late-arrival fallback contracts (salvage recovery, ceasefire escort) | Emergency access keys, reduced pay, rare archive shards | Missed commissions expire cleanly; factions harden stances |
| `SOLO` | Latched (`SOLO_INTACT` / `TOO_LATE_SOLO`) | Independent survival/scout runs bypassing council roster | Direct path to `N-END-SOLO` (`E-99`) per `DA-SOLO-GATE-01` | Town networks stay guarded; solo autonomy preserved |

## Invariants

- Every arrival band (`EARLY`, `ON_TIME`, `LATE`, `SOLO`) remains playable to Act 3 without soft-locking main progression.
- Expired commissions mutate world-state flags explicitly rather than vanishing silently.
- Companion slice and mission coverage imports (`slice_02_act1_to_act2_transition.json`, `slice_03_act2_regional_loops.json`, `assets/coverage/missions.json`) bind directly to these four canonical band tokens.
