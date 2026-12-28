# Ownership

Owns one file per check_id of the sim validator's check set. The checks land here at conversion, derived from the predecessor validator's check set, one file per check, reading constants from `assets/` through the accessor in `sim/constants.py` and never restating them. Until that conversion lands, the directory stands empty; the check set is not reconstructed from partial local copies.
