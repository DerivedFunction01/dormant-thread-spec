# MUSH-NEW-09: Spatial-Temporal Rumor/Infamy Propagation, Distortion and Cross-Town Wanted-Poster Sync

Owner ticket: `MUSH-NEW-09` (4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Cross-references: `TRACE-DECAY-01`, `REZERO-NEW-07`, `assets/coverage/settlements.json`, `docs/lanes/LANE-C-WORLD-MOBS-ECONOMY-SPECS.md`, `docs/lanes/LANE-K-NARRATIVE-BRANCHES-ENDINGS.md`.

## Orthogonal Axes and Exact Member Enums

- `CarrierChannel`: `MERCHANT_CARAVAN`, `GUILD_COURIER_FAST`, `TAVERN_GOSSIP_HOP`, `RELAY_SIGNAL_PULSE`
- `DistortionTier`: `VERBATIM_MATCH`, `EXAGGERATED_SCOPE`, `IDENTITY_CONFLATED`, `MYTHIC_INVERTED`
- `SignalValence`: `HEROIC_PRAISE`, `NEUTRAL_FACT`, `SCANDAL_CAUTION`, `HOSTILE_WANTED`
- `TownSyncState`: `UNINFORMED_LOCAL`, `RUMOR_PENDING`, `POSTER_ACTIVE`, `CORRECTED_RETRACTION`

## Illegal-Combo Guardrails

- `UNINFORMED_LOCAL` cannot arrest based on an unarrived `POSTER_ACTIVE` from a distant town.
- `CORRECTED_RETRACTION` cannot erase prior `HOSTILE_WANTED` posters instantly with zero courier latency.
- `TAVERN_GOSSIP_HOP` MUST degrade fidelity faster than `GUILD_COURIER_FAST`.

## Rumor and Wanted-Poster Propagation Matrix (Anti-Collapse Baseline)

| `CarrierChannel` | `DistortionTier` | `SignalValence` | `TownSyncState` | Propagation Rule |
| --- | --- | --- | --- | --- |
| `GUILD_COURIER_FAST` | `VERBATIM_MATCH` | `HOSTILE_WANTED` | `POSTER_ACTIVE` | Lowest hop distortion; sketch accuracy preserved |
| `MERCHANT_CARAVAN` | `EXAGGERATED_SCOPE` | `SCANDAL_CAUTION` | `RUMOR_PENDING` | Medium latency; arrival tick required per edge |
| `TAVERN_GOSSIP_HOP` | `MYTHIC_INVERTED` | `HEROIC_PRAISE` | `UNINFORMED_LOCAL` | Fast fidelity decay; zero remote arrest power |
| `RELAY_SIGNAL_PULSE` | `IDENTITY_CONFLATED` | `NEUTRAL_FACT` | `CORRECTED_RETRACTION` | Retraction propagates with real courier latency |
