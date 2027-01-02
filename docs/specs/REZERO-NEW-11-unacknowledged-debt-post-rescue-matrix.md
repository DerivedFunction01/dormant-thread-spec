# REZERO-NEW-11: Unacknowledged Debt and Post-Rescue Expectation Drift

Owner ticket: `REZERO-NEW-11` (3-axis matrix: 4 x 3 x 4 = 48 states). Status: `implemented_unverified`.
Cross-references: `REZERO-NEW-02`, `docs/lanes/LANE-K-NARRATIVE-BRANCHES-ENDINGS.md`, `docs/narrative_bible/actor_depth_profiles.md`, `tools/gate/check_dialogue_voice_subtext.py`.

## Orthogonal Axes and Exact Member Enums

- `post_rescue_attitude`: `QUIET_GRATITUDE`, `WOUNDED_PRIDE`, `ENTITLED_DEPENDENCE`, `SUSPICION_OF_MOTIVE`
- `debt_visibility`: `PRIVATE_OATH`, `GUILD_LEDGER_RECORD`, `PUBLIC_FOLK_BALLAD`
- `friction_outlet`: `COOL_WITHDRAWAL`, `UNREASONABLE_REQUEST`, `BACKCHANNEL_UNDERMINE`, `OVERCOMPENSATING_RISK`

## Illegal-Combo Guardrails

- `QUIET_GRATITUDE` cannot pair directly with hostile `BACKCHANNEL_UNDERMINE` without an intervening betrayal event.
- `PRIVATE_OATH` cannot emit public guild ballad rumor drift without a witness leak.
- Dialogue samples MUST avoid blunt exposition of wounded pride; all 4 `post_rescue_attitude` values map to distinct follow-up hooks.

## Post-Rescue Expectation Drift Matrix (Anti-Collapse Baseline)

| `post_rescue_attitude` | `debt_visibility` | `friction_outlet` | Follow-Up Hook |
| --- | --- | --- | --- |
| `QUIET_GRATITUDE` | `PRIVATE_OATH` | `COOL_WITHDRAWAL` | Private repayment quest; no public rumor drift |
| `WOUNDED_PRIDE` | `PUBLIC_FOLK_BALLAD` | `OVERCOMPENSATING_RISK` | Subtext-only pride beat; solo hazard sortie |
| `ENTITLED_DEPENDENCE` | `GUILD_LEDGER_RECORD` | `UNREASONABLE_REQUEST` | Escalating favor demand logged on guild ledger |
| `SUSPICION_OF_MOTIVE` | `GUILD_LEDGER_RECORD` | `BACKCHANNEL_UNDERMINE` | Covert counter-inquiry into rescuer motives |
