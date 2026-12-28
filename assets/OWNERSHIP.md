# Ownership

Owns canonical typed data files, one JSON per domain, each under a schema in data/schemas/. A domain whose records multiply as rows takes the dataset form instead: a declaration file plus JSONL tables, each record under its own schema (the spatial domain, Layout B: `map.json`, `zones.jsonl`, `routes.jsonl`). Nothing else in the repo states these values; prose references them by sentinel.
