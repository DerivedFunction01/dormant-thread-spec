# GOV-A04: Per-Persona Voice, Allegiance, and Schedule Parity Detector

Status: implemented_unverified
Owner: world_merger
Source: Doc A T3-CAST-01

## 1. Per-Persona Detector Record Schema

Every active cast persona must carry a deterministic parity record evaluated during cast audits:
- persona_id: canonical identifier matching the character registry
- voice_markers_present: boolean confirming at least 2 distinct lexical or cadence markers tied to that persona
- allegiance_state: canonical faction or loyalty token matching active world state with zero conflicting tags
- schedule_slot_count: integer count of scheduled routine slots per cycle (minimum 2 active slots unless dormant or incapacitated)
- location_conflict_count: integer count of overlapping schedule slots placing the persona in two locations at once (must equal 0)

## 2. Automated Parity Rules

- Voice parity: fail if a persona's authored dialogue falls below voice_markers_min >= 2 or reuses another persona's signature catchphrase token without explicit disguise flag.
- Allegiance parity: fail if allegiance_state diverges between character registry, faction ledger, and active scene metadata without a logged transition event ID.
- Schedule parity: fail if location_conflict_count > 0 or if a persona appears in a live scene outside their declared schedule window without an override event ID.

## 3. Fail-Closed Enforcement

- Detector emits structured findings per persona_id with status PASS or FAIL and exact field mismatches.
- Any FAIL blocks cast promotion until resolved in source records and re-verified by an independent reviewer.
