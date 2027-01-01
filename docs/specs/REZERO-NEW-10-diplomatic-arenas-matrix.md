# REZERO-NEW-10: Multi-Faction Diplomatic Arenas and Act 2+ Setpieces

Owner ticket: `REZERO-NEW-10` (4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Cross-references: `REZERO-NEW-02`, `REZERO-NEW-03`, `REZERO-NEW-04` (multi-front triage), `LANE-E` (faction matrices), `data/slices/slice_03_act2_regional_loops.json`.

## Orthogonal Axes and Exact Member Enums

- `arena_format`: `GUILD_CHARTER_HEARING`, `EMERGENCY_BRIDGE_SUMMIT`, `PUBLIC_TRIBUNAL`, `CLOSED_ENVOY_PARLEY`
- `coalition_rule`: `SIMPLE_MAJORITY`, `UNANIMOUS_VETO`, `WEIGHTED_TRADE_VOTE`, `DUEL_OR_TRIAL_OVERRIDE`
- `floor_disruption`: `EVIDENCE_AMBUSH`, `WALKOUT_THREAT`, `THIRD_PARTY_INTRUSION`, `CURFEW_OR_CRISIS_CUTOFF`
- `outcome_coupling`: `JOINT_CHARTER_SIGNED`, `SHAKY_CEASEFIRE`, `PROXY_SANCTION_WAR`, `ARENA_COLLAPSE_EXILE`

## Illegal-Combo Guardrails

- `CLOSED_ENVOY_PARLEY` cannot invoke `PUBLIC_TRIBUNAL` crowd-panic modifiers without an explicit minutes leak event.
- `JOINT_CHARTER_SIGNED` cannot commit while a required `UNANIMOUS_VETO` holder is in `WALKOUT_THREAT`.
- `CURFEW_OR_CRISIS_CUTOFF` forces immediate adjournment and emits an active crisis window token routed to `REZERO-NEW-04`.

## Arena Resolution Matrix (Anti-Collapse Baseline)

| `arena_format` | Default `coalition_rule` | Critical Disruption Escalation | Coupled Treaty / Access Output |
| --- | --- | --- | --- |
| `GUILD_CHARTER_HEARING` | `WEIGHTED_TRADE_VOTE` | `EVIDENCE_AMBUSH` shifts trade weight | Tariffs & checkpoint permit ledger update |
| `EMERGENCY_BRIDGE_SUMMIT` | `UNANIMOUS_VETO` | `WALKOUT_THREAT` -> `SHAKY_CEASEFIRE` or `PROXY_SANCTION_WAR` | Bridge crossing curfew & escort matrix |
| `PUBLIC_TRIBUNAL` | `SIMPLE_MAJORITY` | `THIRD_PARTY_INTRUSION` triggers crowd-panic swing | Public blame flag (`REZERO-NEW-07`) or exoneration |
| `CLOSED_ENVOY_PARLEY` | `DUEL_OR_TRIAL_OVERRIDE` | `CURFEW_OR_CRISIS_CUTOFF` -> forced adjournment | Private pact or `ARENA_COLLAPSE_EXILE` |
