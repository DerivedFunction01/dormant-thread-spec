# REZERO-NEW-11: Unacknowledged Debt and Post-Rescue Expectation Drift

- Ticket ID: `REZERO-NEW-11`
- Priority: `P2` (`non_blocking`)
- Seed: Re:Zero
- Owner Lane: `narrative`
- Dependency: `REZERO-NEW-02` (bilateral debt ledger and asymmetric leverage)
- Producer Status: `implemented_unverified` (awaiting independent verifier review)
- Scope: Pre-code deterministic specification only. Zero runtime LLM calls, zero visual or audio asset contracts.
- Anchors: `docs/lanes/LANE-K-NARRATIVE-BRANCHES-ENDINGS.md:2766`, `docs/narrative_bible/actor_depth_profiles.md:1`, `tools/gate/check_dialogue_voice_subtext.py:1`

## 1. Orthogonal 3-Axis State Space (48 States)

The post-rescue relational friction model defines three orthogonal axes yielding `4 x 3 x 4 = 48` discrete states per rescued NPC/actor relationship record:

1. `post_rescue_attitude`:
   - `QUIET_GRATITUDE`
   - `WOUNDED_PRIDE`
   - `ENTITLED_DEPENDENCE`
   - `SUSPICION_OF_MOTIVE`
2. `debt_visibility`:
   - `PRIVATE_OATH`
   - `GUILD_LEDGER_RECORD`
   - `PUBLIC_FOLK_BALLAD`
3. `friction_outlet`:
   - `COOL_WITHDRAWAL`
   - `UNREASONABLE_REQUEST`
   - `BACKCHANNEL_UNDERMINE`
   - `OVERCOMPENSATING_RISK`

## 2. Post-Rescue Expectation Drift Schema Contract

Each tracked post-rescue relationship edge exposes the following typed fields (linking back to `REZERO-NEW-02`):

- `debt_edge_id`: foreign key to the originating rescue/favor debt edge
- `actor_id`: unique identifier of the rescued NPC
- `post_rescue_attitude`: enum from Axis 1
- `debt_visibility`: enum from Axis 2
- `friction_outlet`: enum from Axis 3
- `witness_leak_flag`: boolean (required true before `PRIVATE_OATH` can emit public rumor drift)
- `betrayal_event_id`: optional event key (required before `QUIET_GRATITUDE` may transition into hostile `BACKCHANNEL_UNDERMINE`)
- `followup_hook_id`: deterministic trigger ID mapping to a distinct post-rescue dialogue or quest beat
- `subtext_mode`: `INDIRECT_ACTION_ONLY` (dialogue beats express tension via avoidance, over-correction, or clipped phrasing rather than blunt exposition of wounded pride)
- `last_drift_tick`: integer monotonic tick index

## 3. Cross-Effects and Deterministic Drift Rules

1. **Attitude x Visibility (`post_rescue_attitude x debt_visibility`):**
   - `PRIVATE_OATH` steers repayment toward quiet, unannounced gestures and suppresses public guild rumor drift unless `witness_leak_flag == true`.
   - `GUILD_LEDGER_RECORD` formalizes obligation on institutional books, heightening resentment when an actor wants autonomy or fears ledger leverage.
   - `PUBLIC_FOLK_BALLAD` amplifies social scrutiny around the rescue, multiplying pride friction and accelerating expectation drift.
2. **Wounded Pride Amplification (`WOUNDED_PRIDE x PUBLIC_FOLK_BALLAD`):**
   - When `WOUNDED_PRIDE` pairs with `PUBLIC_FOLK_BALLAD`, `friction_outlet` biases strongly toward `OVERCOMPENSATING_RISK` (taking reckless solo hazards to clear the debt) or `BACKCHANNEL_UNDERMINE` (quietly routing credit or access elsewhere).
3. **Distinct Follow-Up Hooks (Anti-Collapse):**
   - Each of the four `post_rescue_attitude` values maps to a distinct `followup_hook_id` family:
     - `QUIET_GRATITUDE` -> silent material aid or timely warning hook
     - `WOUNDED_PRIDE` -> unasked solo proof-of-worth or clipped refusal hook
     - `ENTITLED_DEPENDENCE` -> escalating second-favor demand hook
     - `SUSPICION_OF_MOTIVE` -> covert verification or withheld-intel hook

## 4. Illegal-Combo Guardrails

Implementations and validation harnesses must reject the following invalid combinations:

1. `QUIET_GRATITUDE` must NOT pair directly with hostile `BACKCHANNEL_UNDERMINE` without a recorded intervening `betrayal_event_id`.
2. `PRIVATE_OATH` must NOT emit `PUBLIC_FOLK_BALLAD` rumor drift without `witness_leak_flag == true`.
3. Uniform eternal-loyalty follow-up hooks across all four `post_rescue_attitude` states fail the gate.
4. Dialogue samples tied to `WOUNDED_PRIDE` must NOT pass `tools/gate/check_dialogue_voice_subtext.py` if they bluntly state the emotion instead of conveying it through action and subtext.

## 5. Anti-Collapse Baseline Matrix (Representative Rows)

Rescued NPCs must diverge across gratitude, wounded pride, entitlement, and suspicion states with distinct follow-up hooks; uniform loyalty after a single rescue fails the gate.

| Post-Rescue Attitude | Debt Visibility | Friction Outlet | Follow-Up Trigger / Subtext Beat |
| --- | --- | --- | --- |
| `QUIET_GRATITUDE` | `PRIVATE_OATH` | `OVERCOMPENSATING_RISK` | Leaves repaired gear or supply cache silently before dawn |
| `QUIET_GRATITUDE` | `GUILD_LEDGER_RECORD` | `COOL_WITHDRAWAL` | Settles exact ledger line early; keeps conversation terse |
| `WOUNDED_PRIDE` | `GUILD_LEDGER_RECORD` | `COOL_WITHDRAWAL` | Declines joint contract; takes steeper solo route instead |
| `WOUNDED_PRIDE` | `PUBLIC_FOLK_BALLAD` | `OVERCOMPENSATING_RISK` | Volunteers first for hazardous vanguard after hearing song |
| `WOUNDED_PRIDE` | `PUBLIC_FOLK_BALLAD` | `BACKCHANNEL_UNDERMINE` | Redirects a minor commission away to prove independence |
| `ENTITLED_DEPENDENCE` | `PRIVATE_OATH` | `UNREASONABLE_REQUEST` | Frames prior rescue as an open promise covering next crisis |
| `ENTITLED_DEPENDENCE` | `PUBLIC_FOLK_BALLAD` | `UNREASONABLE_REQUEST` | Asks for public escrow backing citing shared heroic legend |
| `SUSPICION_OF_MOTIVE` | `GUILD_LEDGER_RECORD` | `BACKCHANNEL_UNDERMINE` | Checks third-party copies of ledger before sharing patrol route |

## 6. Acceptance Criteria and Verification Checks

- **AC-1:** Post-rescue state table covers all 3 axes (`4 x 3 x 4 = 48` states) with explicit follow-up dialogue/quest triggers.
- **AC-2:** Subtext check confirms dialogue samples avoid blunt exposition of `WOUNDED_PRIDE`.
- **VC-1 (Illegal Combo):** Validation test rejects `QUIET_GRATITUDE` + `BACKCHANNEL_UNDERMINE` when `betrayal_event_id` is unset.
- **VC-2 (Leak Guard):** Rumor test rejects `PRIVATE_OATH` emitting `PUBLIC_FOLK_BALLAD` drift when `witness_leak_flag == false`.
- **VC-3 (Coverage):** Coverage test confirms all four `post_rescue_attitude` values map to distinct `followup_hook_id` targets.
