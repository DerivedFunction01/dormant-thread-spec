# BOTW-NEW-06: Multi-Actor Camp Alert Ecology, Hazard Barrels and Opportunistic Item Stealing

Owner ticket: `BOTW-NEW-06` (4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Cross-references: `SITE-ARCH-01`, `MOB-SOC-01`, `NOISE-SIG-01`, `assets/coverage/sites.json`, `docs/lanes/LANE-I-SITES-RUINS-CAMPS-TOWNS-ECOSYSTEMS.md`, `docs/lanes/LANE-J-COMBAT-STEALTH-DETECTION.md`.

## Orthogonal Axes and Exact Member Enums

- `camp_alert_tier`: `UNAWARE_ROUTINE`, `CURIOUS_INVESTIGATE`, `HOSTILE_SWARM`, `LOCKDOWN_REINFORCED`
- `camp_hazard_prop`: `NONE_BARREN`, `VOLATILE_FUEL_CASK`, `SUSPENDED_ROCK_LOAD`, `SIGNAL_HORN_POST`
- `opportunism_behavior`: `IGNORES_LOOT`, `DROPPED_GEAR_GRAB`, `FOOD_BAIT_DISTRACT`, `SCAVENGER_FLEE`
- `sentry_relay_link`: `ISOLATED_OUTPOST`, `VISUAL_BEACON_PAIR`, `RUNNER_DISPATCH`, `MULTI_CAMP_NETWORK`

## Illegal-Combo Guardrails

- `ISOLATED_OUTPOST` cannot instantaneously summon reinforcements from an unconnected `MULTI_CAMP_NETWORK`.
- `UNAWARE_ROUTINE` cannot execute `LOCKDOWN_REINFORCED` patrol formations.
- Destroying or jamming `SIGNAL_HORN_POST` MUST block neighboring camp alert propagation.

## Camp Alert Ecology and Relay Matrix (Anti-Collapse Baseline)

| `camp_alert_tier` | `camp_hazard_prop` | `opportunism_behavior` | `sentry_relay_link` | Systemic Outcome |
| --- | --- | --- | --- | --- |
| `UNAWARE_ROUTINE` | `SIGNAL_HORN_POST` | `FOOD_BAIT_DISTRACT` | `ISOLATED_OUTPOST` | Shifts actor away from guard post; sabotageable horn |
| `CURIOUS_INVESTIGATE` | `VOLATILE_FUEL_CASK` | `IGNORES_LOOT` | `VISUAL_BEACON_PAIR` | Ignition triggers blast panic and alert escalation |
| `HOSTILE_SWARM` | `SUSPENDED_ROCK_LOAD` | `DROPPED_GEAR_GRAB` | `RUNNER_DISPATCH` | Unarmed actor upgrades threat with dropped gear |
| `LOCKDOWN_REINFORCED` | `NONE_BARREN` | `SCAVENGER_FLEE` | `MULTI_CAMP_NETWORK` | Connected relay dispatches reinforcement sweep |
