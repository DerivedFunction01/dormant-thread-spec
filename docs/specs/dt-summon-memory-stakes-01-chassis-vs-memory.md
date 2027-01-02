# DT-SUMMON-MEMORY-STAKES-01: Chassis Rebuildability vs Memory Loss and Human Companion Stakes

Status: implemented_unverified
Ticket: DT-SUMMON-MEMORY-STAKES-01
Owner lane: narrative
Scope: Headless specification and planner contract only (zero visual, animation, UI chrome, or audio asset contracts).

## 1. Purpose and Single-Owner Scope

This specification owns the persistence, recovery, and permanent-loss asymmetry separating rebuildable golem hardware from un-backed-up diverged construct memories, paired with irreversible human companion pruning stakes.

It explicitly excludes:
- Active roaming squad caps, mass envelopes, and autonomous loop dispatch (owned separately by the squad-cap specification).
- Reverse-engineering unlock progression for golem fabrication (owned separately by the golem reverse-engineering specification).
- Universal lossless respawn or cloud-restore mechanics. Every loss class enforces real narrative and mechanical cost.

## 2. Core Asymmetry: Rebuildable Chassis vs Permanently Lost Memory

Construct identity separates into two distinct layers with opposite recovery rules:

1. **Physical Chassis (Rebuildable):** Locally fabricated masonry, basalt, limestone, or SiC-ceramic frames can be repaired, recast, or replaced at a capable site given time and local raw materials. Destroying a chassis imposes material cost, downtime, and tactical disruption, not permanent erasure of the blueprint.
2. **Memory State (Split into Synced vs Diverged):**
   - **Synced Snapshot (`last_sync_checkpoint`):** A discrete backup recorded explicitly at a physical docking/sync anchor. Only state captured up to that checkpoint survives core loss.
   - **Un-Backed-Up Diverged Memory (`diverged_delta`):** Every field observation, micro-adaptation, learned hazard heuristic, route adjustment, and relational/behavioral drift accumulated after the last physical sync. If the memory core is destroyed or corrupted before returning to sync, `diverged_delta` is **permanently lost** and cannot be reconstructed from the chassis blueprint or prior snapshot.

Field-isolation invariant:
- No zero-latency universal wireless backup exists across arbitrary terrain. Constructs operating away from a physical sync anchor accumulate real divergence risk proportional to elapsed time, encounters, and un-synced local learning.

## 3. Human Companion Pruning Stakes

Human companions occupy a categorically different loss tier from both golems and electronic drones:

- **Zero Snapshot Restore:** Human companions have no backup checkpoint, no chassis rebuild path, and no synthetic replacement that preserves continuity of self.
- **Irreversible Branch Pruning:** Permanent loss or departure of a human companion prunes their unique narrative branches, faction testimony, trust history, and unshared personal knowledge from the active world state.
- **Witness and Grief Coupling:** Unlike routine golem chassis loss (logged as material attrition and memory rollback), human companion loss triggers persistent world/faction memory mutations, survivor dialogue shifts, and permanent closure of companion-specific relationship hooks.
- **No Construct Substitution Rule:** Rebuilding a golem chassis or naming a new construct after a lost human companion never mechanically restores, satisfies, or un-prunes the lost human's narrative flags.

## 4. Anti-Collapse Comparison Matrix

| Entity / Layer | Physical Recovery | Memory Continuity on Destruction | Permanent Loss Payload | Narrative Stake Class |
| --- | --- | --- | --- | --- |
| Golem Chassis (local masonry/ceramic) | Rebuildable with local materials and workshop time | N/A (hardware shell only) | Lost labor, materials, and field tempo | Attrition / Logistics |
| Golem Synced Snapshot | Restorable onto a fresh compatible core at sync anchor | Preserved strictly up to `last_sync_checkpoint` | None before checkpoint; everything after it | Baseline Rollback |
| Golem Diverged Memory (`diverged_delta`) | Not rebuildable from blueprint | **Permanently lost** on un-synced core destruction | Un-synced field learning, route habits, behavioral drift | Irreversible Construct Drift Loss |
| Scarce Electronic Drone | Not locally rebuildable without scarce salvage parts | Lost unless telemetry was manually offloaded | Rare pre-collapse hardware plus un-offloaded sensor logs | Hardware Scarcity + Data Loss |
| Human Companion | **Non-rebuildable** | **Permanently lost** (zero backup) | Living personhood, unique testimony, trust arc, pruned branches | Irreversible Narrative Pruning |

## 5. Typed Schema Contract

Minimal canonical fields governing construct memory risk and companion pruning:

```json
{
  "construct_memory_state": {
    "unit_id": "string (unique)",
    "chassis_rebuildable": "boolean (true for local golems, false for scarce drones without parts)",
    "last_sync_checkpoint_id": "string | null",
    "last_sync_tick": "integer (>= 0)",
    "has_diverged_delta": "boolean",
    "diverged_event_count": "integer (>= 0)",
    "diverged_tags": ["route_learning | hazard_heuristic | behavioral_drift | site_observation | relational_imprint"],
    "core_intact": "boolean"
  },
  "chassis_recovery_event": {
    "unit_id": "string",
    "previous_core_intact": "boolean",
    "restored_from_checkpoint_id": "string | null",
    "lost_diverged_event_count": "integer (>= 0)",
    "lost_diverged_tags": ["string"],
    "recovery_mode": "chassis_repair_core_intact | rebuild_restore_snapshot | rebuild_blank_core",
    "tick": "integer (>= 0)"
  },
  "human_companion_pruning_event": {
    "companion_id": "string",
    "outcome": "permanent_loss | irreversible_departure",
    "pruned_branch_ids": ["string"],
    "witness_flag_ids": ["string"],
    "substitutable_by_construct": false,
    "tick": "integer (>= 0)"
  }
}
```

## 6. Guardrails and Illegal Transitions

1. **No lossless un-synced recovery:** If `core_intact == false` and `has_diverged_delta == true`, restoring the unit must emit `recovery_mode = "rebuild_restore_snapshot"` (or `"rebuild_blank_core"` if `last_sync_checkpoint_id == null`) with `lost_diverged_event_count > 0`. Carrying un-synced `diverged_tags` across core destruction is invalid.
2. **No silent cloud sync:** `last_sync_checkpoint_id` and `last_sync_tick` advance only through an explicit physical sync action at a registered anchor, never automatically during remote field traversal.
3. **No human backup:** Human companions cannot enter `construct_memory_state`, cannot reference `last_sync_checkpoint_id`, and always satisfy `substitutable_by_construct == false`.
4. **No un-pruning via renaming or rebuilding:** A `human_companion_pruning_event` permanently locks its `pruned_branch_ids` for the remainder of the timeline; rebuilding any golem never clears or re-opens those branches.

## 7. Narrative Consequence Rules

- **Safe Sync Cadence vs Field Reach:** Pushing deeper without returning to a sync anchor creates genuine dramatic tension between keeping a golem's field-earned instincts and protecting its chassis.
- **Personality Regression Beat:** Restoring a golem from an older checkpoint produces an observable continuity gap: the unit remembers prior synced orders and habits but lacks awareness of events that happened after `last_sync_tick`.
- **Distinct Weight of Human Loss:** Story beats treat a lost golem core as an unsettling partial erasure of shared work and diverged memory, while a lost human companion is framed as total, non-negotiable pruning of a living witness and ally.

## 8. Verification Checklist (For Independent Verifier)

When verifying `DT-SUMMON-MEMORY-STAKES-01`, confirm all of the following on this file:

- [ ] Rebuildable golem chassis is clearly separated from permanently lost un-backed-up diverged memories.
- [ ] Synced checkpoint (`last_sync_checkpoint`) vs un-synced `diverged_delta` recovery rules prevent lossless remote respawn.
- [ ] Human companion pruning stakes are explicitly defined as non-rebuildable, non-backed-up, and permanently branch-pruning.
- [ ] Anti-collapse comparison matrix differentiates golem chassis, synced snapshot, diverged memory, scarce electronic drone, and human companion.
- [ ] Typed schema and illegal-transition guardrails enforce `lost_diverged_event_count > 0` on un-synced core destruction and `substitutable_by_construct == false`.
- [ ] Repo hygiene clean: zero banned separator characters (`U+2013`, `U+2014`, `U+00B7`), zero Drive IDs, zero absolute sandbox paths, zero hardcoded active commit SHAs, zero visual/audio asset contracts.
