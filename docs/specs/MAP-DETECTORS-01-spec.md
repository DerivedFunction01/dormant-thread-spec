# MAP-DETECTORS-01: Completeness-Map Detector Implementation Status Contract

Owner ticket: `MAP-DETECTORS-01` (`missing_component`, `unrated` awaiting triage). Status: `implemented_unverified`.

## Detector Status Classification

| Status Token | Meaning | Gate Behavior |
| --- | --- | --- |
| `implemented_code_check` | Backed by an executable lint leg in `tools/gate/check.py` | Runs every gate invocation; blocks on non-zero findings |
| `declared_not_implemented` | Declared `code_check` with no backing lint leg yet | Emitted explicitly in gate report; never reported as passing |
| `judgment_covered` | Reviewed by clean-context human/reviewer checklist | Requires cited reviewer verdict artifact |

## Invariants

- Every completeness-map detector entry MUST carry an explicit `implementation_status` field drawn from the table above.
- No detector marked `declared_not_implemented` may be counted toward automated `code_check` coverage.
