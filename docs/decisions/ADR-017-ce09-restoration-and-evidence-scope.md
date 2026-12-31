# ADR-017: CE-09 restored; dated evidence records stand outside its scan

## Decision

Two determinations land in this act.

Restoration. CE-09, the Prime Body morphology leg of `tools/gate/check_code_enforcement.py` (ADR-002's ban on quadruped and Spot-class forms for the player's body), stands restored to the form commit b0fbe3f gave it, with its invocation in `tools/gate/check.py`. The leg was lost when commit 7c2b255 replaced the checker wholesale; that commit's subject names no CE-09 removal, and no ledger row or decision record carries one, so the loss stands as a silent drop, not a ruling. The leg's tests stood in `tests/test_code_enforcement.py` throughout, and the restoration is verified against them.

Evidence scope. CE-09's scan excludes the dated evidence records under `ledger/verification/`, in the same class as its standing exclusion of `archive/`. An evidence record quotes the findings it verifies, banned terms included; it is a record about authored content, not an authored surface. The content rule itself is unchanged: the ban governs lanes, slices, assets, and every other authored surface exactly as restored.

## Basis

Gemini's pre-unpause check run against master 71ab3b0 reported the CE-09 tests failing on the missing function. The restoration's first run over the standing tree convicted seven lines: three carrying the banned, superseded token TIER_0_SPOT_PRIME in two lane documents, and four quoting the word quadruped inside the verification pass's evidence record. The token convictions are genuine drift under ADR-002 and are cured in this act to the canonical token the rule itself prescribes, TIER_0_PRIME_HUMANOID, which already stands in the enum's owning surfaces. The evidence convictions are the scope question this record settles.

## Consequences

- A future removal of a gate leg without a decision record naming it is a defect against this record; the leg's tests standing while its function is gone is the detection form.
- Dated records under `ledger/verification/` are evidence class for every morphology scan, present and future; a scan that convicts a quoted finding inside one is mis-scoped, and the cure is the scope, never an edit to the record.
- The two lane documents' sync lines now carry the canonical tier token; any surface reintroducing TIER_0_SPOT_PRIME outside a deprecation context convicts under CE-09 as restored.
