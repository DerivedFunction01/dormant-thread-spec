# Ownership

Owns the instance extension declarations for the skills this repo carries, in canonical placement at `docs/instances/<skill>.json`: one JSON file per skill, holding that skill's instance extension entries for this repo. It also holds `regression_cases.json`, a companion data file for the loop (regression cases the loop's skills assert against), which is data for the instance extensions, not an instance extension itself.

Instance extension contents are imported as-is and are not edited in this directory by hand; a change to an entry is a change to its source declaration, re-imported here. Every other surface that needs an instance value reads it from here.
