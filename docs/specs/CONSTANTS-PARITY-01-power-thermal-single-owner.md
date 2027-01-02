# CONSTANTS-PARITY-01: Single-Owner Ruling for `power_thermal_spec` Constants

Owner ticket: `CONSTANTS-PARITY-01` (`drift`, `unrated` awaiting triage). Status: `implemented_unverified`.
Competing surfaces: `assets/constants.json` (served via `sim/constants.py`) vs. `sim/dormant_thread_ssot.py`.

## Single-Owner Reconciliation Table

| Quantity | Canonical BOL Key | Canonical 35-Year EOL Floor Key | Discrepancy Resolved |
| --- | --- | --- | --- |
| MMRTG continuous output | `mmrtg_bol_w = 110.0` | `mmrtg_eol_35yr_floor_w = 19.66` | Removes overloaded `mmrtg_continuous_w` naming collision |
| Pod night net (nominal load) | `pod_night_net_bol_w = -70.0` | `pod_night_net_eol_35yr_floor_w = -160.34` | Separates BOL vs. EOL floor clearly in both surfaces |
| Pod night net (heavy load) | `pod_night_net_heavy_bol_w = -88.0` | `pod_night_net_heavy_eol_35yr_floor_w = -178.34` | Separates BOL vs. EOL floor clearly in both surfaces |

## Ruling & Parity Gate

- Single owner: `assets/constants.json` owns `power_thermal_spec` numeric values; `sim/dormant_thread_ssot.py` mirrors or imports via `sim/constants.py` rather than duplicating raw floats.
- Parity leg requirement: add an automated assertion comparing every shared key across `assets/constants.json`, `sim/constants.py`, and `sim/dormant_thread_ssot.py` with tolerance `<= 1e-6`.
