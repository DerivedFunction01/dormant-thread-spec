#!/usr/bin/env python3
"""
Dormant Thread Pre-Code Spec-Validation Harness v3.

Strictly a disposable headless spec-validation harness (NOT production game code,
NO game engine, NO GUI, NO visuals/audio, NO runtime LLM).

Implements the core v2 spec contracts from TEXT-ENGINE-AND-HTN-PLANNING-SPEC-PLAN-2026-12-25.md:
- Generalized slice start_node & Machinations power-key resolution (fixes Slice 2 false positives)
- Integer fixed-point state (mWh, g, dC, bps) with canonical SHA-256 state digest
- Closed ERR_* rejection taxonomy (atomic hard-fail, zero state mutation on error)
- Append-only events.jsonl event sourcing + fixed --replay-log alignment & digest check
- Deterministic PRNG substream derivation: uint64(SHA-256(seed:domain:turn:seq)[:16])
- DT-RIP-PWR-01..03 MMRTG decay, 120-day solar/storm derate, cold ohmic sag & brownout checks
- Minimal DT-GF-01 & DT-GF-02 greenfield primitive hooks
- Static 61x21 regional and 41x15 site 7-bit ASCII map renderer (--ascii)
- 4 automated bot policies + spare_bodies_alive=1 (standard) / 0 (hardcore) sweep
"""

from __future__ import annotations

import argparse
from collections import deque
from dataclasses import dataclass, asdict
import hashlib
import importlib.util
import json
import os
import re
import sys
from typing import Any, Dict, List, Optional, Tuple


SCHEMA_VERSION = "2.0.0"
VALIDATOR_VERSION = "3.8.0"
RESERVE_FLOOR_MWH = 120_000
SAFE_MASS_G = 8_000
BURST_MASS_G = 14_000

PRNG_DOMAINS = ("WORLD", "FAUNA", "ASSAY", "EMI", "PATROL")

CLOSED_ERROR_CODES = (
    "ERR_UNKNOWN_OPERATOR",
    "ERR_INVALID_TARGET",
    "ERR_PRECONDITION_FAILED",
    "ERR_INSUFFICIENT_POWER",
    "ERR_RESERVE_FLOOR",
    "ERR_MASS_CAP_EXCEEDED",
    "ERR_PORT_MISMATCH",
    "ERR_ACT_GATE_VIOLATION",
    "ERR_IDEMPOTENT_REPLAY",
    "ERR_STALE_STREAM_POS",
    "ERR_SCHEMA_MISMATCH",
)

REGIONS = (
    "R1_scene_and_node",
    "R2_calendar_and_env",
    "R3_power_and_body",
    "R4_narrative_flags",
    "R5_threat_and_acoustics",
)

BANNED_SEPARATORS = ("\u2014", "\u2013", "\u00b7", "\u2022", "|", "---")


@dataclass
class Finding:
    check_id: str
    severity: str
    category: str
    summary: str
    linked_dt_ids: List[str]
    provenance: str


def prng_substream(master_seed_hex: str, domain: str, turn_id: int, seq: int) -> int:
    if domain not in PRNG_DOMAINS:
        raise ValueError(f"Unknown PRNG domain: {domain}")
    raw = f"{master_seed_hex}:{domain}:{turn_id}:{seq}".encode("utf-8")
    digest = hashlib.sha256(raw).hexdigest()[:16]
    return int(digest, 16)


def to_mwh(wh: float) -> int:
    return int(round(float(wh) * 1000.0))


def to_g(kg: float) -> int:
    return int(round(float(kg) * 1000.0))


def to_dc(c: float) -> int:
    return int(round(float(c) * 10.0))


def to_bps(ratio: float) -> int:
    return int(round(float(ratio) * 10000.0))


def canonical_state_digest(state: Dict[str, Any]) -> str:
    payload = json.dumps(state, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def resolve_start_node(data: Dict[str, Any]) -> str:
    meta = data.get("meta", {})
    if meta.get("target_start_node"):
        return str(meta["target_start_node"])
    var_node = data.get("variables", {}).get("current_node", {})
    if var_node.get("initial_value"):
        return str(var_node["initial_value"])
    scenes = data.get("scenes_and_nodes", {})
    for nid, sc in scenes.items():
        if not sc.get("is_terminal", False):
            return str(nid)
    return next(iter(scenes.keys()))


def build_initial_fixed_state(
    data: Dict[str, Any],
    spare_bodies: int,
    override_start_wh: Optional[float] = None,
) -> Dict[str, Any]:
    vars_ = data.get("variables", {})

    def val(name: str, default: Any) -> Any:
        entry = vars_.get(name)
        if not entry:
            return default
        v = entry.get("initial_value")
        if v is None or (isinstance(v, str) and v.upper() in ("UNSPECIFIED", "CONFLICTING", "UNSET", "UNKNOWN")):
            return default
        return v

    def sfloat(name: str, default: float) -> float:
        try:
            return float(val(name, default))
        except (TypeError, ValueError):
            return default

    def sint(name: str, default: int) -> int:
        try:
            return int(round(float(val(name, default))))
        except (TypeError, ValueError):
            return default

    start_wh = override_start_wh if override_start_wh is not None else sfloat("battery_wh", 282.0)
    cap_wh = sfloat("battery_cap_wh", max(start_wh, 564.0))
    reserve_wh = sfloat("reserve_floor_wh", 120.0)

    state = {
        "schema_version": SCHEMA_VERSION,
        "slice_id": str(data["meta"]["slice_id"]),
        "current_node": resolve_start_node(data),
        "day": sint("day", 0),
        "time_slot": str(val("time_slot", "DAWN")),
        "ambient_dc": to_dc(sfloat("ambient_c", 12.0)),
        "battery_mwh": to_mwh(start_wh),
        "battery_cap_mwh": to_mwh(cap_wh),
        "reserve_floor_mwh": to_mwh(reserve_wh),
        "carried_g": to_g(sfloat("carried_mass_kg", 0.0)),
        "dry_mass_g": to_g(sfloat("dry_mass_kg", 37.86)),
        "spare_bodies_alive": int(spare_bodies),
        "act_2_boundary_crossed": bool(val("act_2_boundary_crossed", False)),
        "has_unresolved_critical_entry": bool(val("has_unresolved_critical_entry", False)),
        "zone_0_quarantine_decoded": bool(val("zone_0_quarantine_decoded", False)),
        "apex_displacement_flag": bool(val("apex_displacement_flag", False)),
        "forensic_ledger_bps": to_bps(sfloat("forensic_ledger_complete", 0.0)),
        "rune_vm_mastery_tier": sint("rune_vm_mastery_tier", 0),
        "faraday_bps": to_bps(sfloat("faraday_integrity", 1.0)),
        "fc_chassis_wear_bps": to_bps(sfloat("fc_chassis_wear", 0.0)),
        "mana_compute_origin": str(val("mana_compute_origin", "PLAYER_FULL")),
        "fc_catalyst_type": str(val("fc_catalyst_type", "UNSET")),
        "boundary_contact_mode": str(val("boundary_contact_mode", "UNSET")),
        "relay_tx_mode": str(val("relay_tx_mode", "IDLE_WATCH")),
    }

    # Dynamic hydration for slice-specific variables not in the built-in dict
    # (preserves fixed-point aliases and skips unspecified/conflicting placeholders).
    _aliased = {
        "battery_wh",
        "battery_cap_wh",
        "reserve_floor_wh",
        "carried_mass_kg",
        "dry_mass_kg",
        "ambient_c",
        "forensic_ledger_complete",
        "faraday_integrity",
        "fc_chassis_wear",
        "spare_bodies_alive",
        "current_node",
        "schema_version",
        "slice_id",
    }
    for vname, entry in sorted(vars_.items()):
        if vname in state or vname in _aliased or not isinstance(entry, dict):
            continue
        iv = entry.get("initial_value")
        if iv is None:
            continue
        if isinstance(iv, str) and iv.upper() in ("UNSPECIFIED", "CONFLICTING", "UNSET", "UNKNOWN"):
            continue
        vtype = str(entry.get("type", "")).lower()
        if isinstance(iv, bool) or vtype == "bool":
            state[vname] = bool(iv) if isinstance(iv, bool) else str(iv).lower() == "true"
        elif isinstance(iv, int) or vtype == "int":
            try:
                state[vname] = int(round(float(iv)))
            except (TypeError, ValueError):
                pass
        elif isinstance(iv, float) or vtype == "float":
            try:
                state[vname] = round(float(iv), 6)
            except (TypeError, ValueError):
                pass
        elif isinstance(iv, (dict, list)):
            raise ValueError(f"ERR_STRUCTURED_INITIAL_VALUE: {vname}")
        else:
            state[vname] = str(iv)

    return state


def eval_condition(expr: str, state: Dict[str, Any]) -> bool:
    e = expr.strip()
    if not e:
        return True
    m = re.match(r"^([a-zA-Z0-9_]+)\s*(==|!=|>=|<=|>|<)\s*(.+)$", e)
    if not m:
        raise ValueError(f"ERR_UNKNOWN_OPERATOR: unparsed condition {e!r}")
    key, op, raw_rhs = m.group(1), m.group(2), m.group(3).strip().strip('"').strip("'")

    # Map float slice names onto fixed-point state keys cleanly
    lhs: Any
    rhs: Any
    if key == "battery_wh":
        lhs = state["battery_mwh"]
        rhs = to_mwh(float(raw_rhs))
    elif key == "carried_mass_kg":
        lhs = state["carried_g"]
        rhs = to_g(float(raw_rhs))
    elif key == "ambient_c":
        lhs = state["ambient_dc"]
        rhs = to_dc(float(raw_rhs))
    elif key == "forensic_ledger_complete":
        lhs = state["forensic_ledger_bps"]
        rhs = to_bps(float(raw_rhs))
    else:
        lhs = state.get(key)
        if isinstance(lhs, bool):
            rhs = raw_rhs.lower() == "true"
        elif isinstance(lhs, int):
            try:
                rhs = int(raw_rhs)
            except ValueError:
                rhs = int(round(float(raw_rhs)))
        elif isinstance(lhs, float):
            try:
                rhs = round(float(raw_rhs), 6)
            except ValueError:
                rhs = raw_rhs
        else:
            rhs = raw_rhs

    if lhs is None:
        return False
    if op == "==":
        return lhs == rhs
    if op == "!=":
        return lhs != rhs
    if op == ">=":
        return lhs >= rhs
    if op == "<=":
        return lhs <= rhs
    if op == ">":
        return lhs > rhs
    if op == "<":
        return lhs < rhs
    return False


def apply_effect(eff: str, state: Dict[str, Any]) -> None:
    s = eff.strip()
    if not s:
        raise ValueError(f"EFFECT-PARSE-01: unparsed effect {eff!r}")
    m_if = re.match(r"^if\s+(.+?)\s+then\s+(.+?)\s+else\s+(.+)$", s)
    if m_if:
        cond_expr, then_eff, else_eff = m_if.group(1), m_if.group(2), m_if.group(3)
        branch = then_eff if eval_condition(cond_expr, state) else else_eff
        apply_effect(branch, state)
        return
    m_cmp = re.match(r"^([a-zA-Z0-9_]+)\s*(\+=|-=)\s*(.+)$", s)
    if m_cmp:
        key, op, raw_rhs = m_cmp.group(1), m_cmp.group(2), m_cmp.group(3).strip().strip('"').strip("'")
        sign = 1.0 if op == "+=" else -1.0
        delta_f = sign * float(raw_rhs)
        if key == "battery_wh":
            state["battery_mwh"] = max(0, min(state["battery_cap_mwh"], state["battery_mwh"] + to_mwh(delta_f)))
        elif key == "carried_mass_kg":
            state["carried_g"] = max(0, state["carried_g"] + to_g(delta_f))
        elif key == "ambient_c":
            state["ambient_dc"] = state["ambient_dc"] + to_dc(delta_f)
        elif key == "forensic_ledger_complete":
            state["forensic_ledger_bps"] = max(0, min(10_000, state["forensic_ledger_bps"] + to_bps(delta_f)))
        elif key in state and isinstance(state[key], bool):
            raise ValueError(f"EFFECT-PARSE-01: compound operator on bool key {key!r} in {eff!r}")
        elif key in state and isinstance(state[key], int):
            state[key] = state[key] + int(round(delta_f))
        elif key in state and isinstance(state[key], float):
            state[key] = round(state[key] + delta_f, 6)
        elif key not in state:
            if re.match(r"^-?\d+$", raw_rhs):
                state[key] = int(round(delta_f))
            else:
                state[key] = round(delta_f, 6)
        else:
            raise ValueError(f"EFFECT-PARSE-01: compound operator on non-numeric key {key!r} in {eff!r}")
        return
    m = re.match(r"^([a-zA-Z0-9_]+)\s*=\s*(.+)$", s)
    if not m:
        raise ValueError(f"EFFECT-PARSE-01: unparsed effect {eff!r}")
    key, raw_rhs = m.group(1), m.group(2).strip().strip('"').strip("'")
    if raw_rhs.startswith("clamp("):
        m_cl = re.match(r"^clamp\(([^,]+),\s*([^,]+),\s*([^,]+)\)$", raw_rhs)
        if not m_cl:
            raise ValueError(f"EFFECT-PARSE-01: unparsed clamp effect {eff!r}")
        expr_s, lo_s, hi_s = (g.strip() for g in m_cl.groups())
        try:
            lo_val = float(lo_s)
            hi_val = float(hi_s)
        except ValueError as exc:
            raise ValueError(f"EFFECT-PARSE-01: non-numeric clamp bounds in {eff!r}") from exc

        def _resolve_num_token(tok: str) -> float:
            tok = tok.strip()
            if tok == "battery_wh" and "battery_mwh" in state:
                return float(state["battery_mwh"]) / 1000.0
            if tok == "carried_mass_kg" and "carried_g" in state:
                return float(state["carried_g"]) / 1000.0
            if tok == "ambient_c" and "ambient_dc" in state:
                return float(state["ambient_dc"]) / 10.0
            if tok == "forensic_ledger_complete" and "forensic_ledger_bps" in state:
                return float(state["forensic_ledger_bps"]) / 10_000.0
            if tok in state and isinstance(state[tok], (int, float)) and not isinstance(state[tok], bool):
                return float(state[tok])
            try:
                return float(tok)
            except ValueError as exc:
                raise ValueError(f"EFFECT-PARSE-01: unknown numeric token {tok!r} in {eff!r}") from exc

        m_bin = re.match(r"^([a-zA-Z0-9_.+-]+)\s*([+-])\s*([a-zA-Z0-9_.]+)$", expr_s)
        if m_bin:
            a_val = _resolve_num_token(m_bin.group(1))
            b_val = _resolve_num_token(m_bin.group(3))
            expr_val = a_val + b_val if m_bin.group(2) == "+" else a_val - b_val
        elif re.match(r"^[+-]?[a-zA-Z0-9_.]+$", expr_s):
            if expr_s.startswith("-"):
                expr_val = -_resolve_num_token(expr_s[1:])
            elif expr_s.startswith("+"):
                expr_val = _resolve_num_token(expr_s[1:])
            else:
                expr_val = _resolve_num_token(expr_s)
        else:
            raise ValueError(f"EFFECT-PARSE-01: unparsed clamp expression {expr_s!r} in {eff!r}")
        if lo_val > hi_val:
            raise ValueError(f"EFFECT-PARSE-01: invalid clamp bounds ({lo_val} > {hi_val}) in {eff!r}")
        raw_rhs = str(max(lo_val, min(hi_val, expr_val)))
    if key == "battery_wh":
        state["battery_mwh"] = max(0, min(state["battery_cap_mwh"], to_mwh(float(raw_rhs))))
    elif key == "carried_mass_kg":
        state["carried_g"] = max(0, to_g(float(raw_rhs)))
    elif key == "ambient_c":
        state["ambient_dc"] = to_dc(float(raw_rhs))
    elif key == "forensic_ledger_complete":
        state["forensic_ledger_bps"] = max(0, min(10_000, to_bps(float(raw_rhs))))
    elif key in state and isinstance(state[key], bool):
        state[key] = raw_rhs.lower() == "true"
    elif key in state and isinstance(state[key], int):
        state[key] = int(round(float(raw_rhs)))
    elif key in state and isinstance(state[key], float):
        state[key] = round(float(raw_rhs), 6)
    else:
        state[key] = raw_rhs


def apply_verb_atomic(
    state: Dict[str, Any],
    verb: Dict[str, Any],
    scenes: Dict[str, Any],
    seen_keys: Optional[set] = None,
    idempotency_key: Optional[str] = None,
) -> Tuple[str, Optional[str], Optional[Dict[str, Any]], Dict[str, Any]]:
    """Apply a verb atomically using closed ERR_* codes. Zero mutation on rejection."""
    if idempotency_key and seen_keys is not None and idempotency_key in seen_keys:
        return ("REJECTED", "ERR_IDEMPOTENT_REPLAY", None, state)
    if state["current_node"] != verb["from_scene"]:
        return ("REJECTED", "ERR_PRECONDITION_FAILED", None, state)
    dest = verb["to_scene"]
    if dest not in scenes:
        return ("REJECTED", "ERR_INVALID_TARGET", None, state)
    dest_scene = scenes[dest]
    if dest_scene.get("sapients_allowed", False) and not state.get("act_2_boundary_crossed", False):
        # Allow explicit boundary-crossing verb that itself sets act_2_boundary_crossed = true
        sets_flag = any(e.replace(" ", "").startswith("act_2_boundary_crossed=true") for e in verb.get("effects", []))
        if not sets_flag:
            return ("REJECTED", "ERR_ACT_GATE_VIOLATION", None, state)
    for pre in verb.get("preconditions", []):
        try:
            ok_pre = eval_condition(pre, state)
        except ValueError:
            return ("REJECTED", "ERR_UNKNOWN_OPERATOR", None, state)
        if not ok_pre:
            return ("REJECTED", "ERR_PRECONDITION_FAILED", None, state)
    new_mass_g = state["carried_g"] + to_g(float(verb.get("kg_delta", 0.0)))
    if new_mass_g > BURST_MASS_G:
        return ("REJECTED", "ERR_MASS_CAP_EXCEEDED", None, state)
    wh_delta_mwh = to_mwh(float(verb.get("wh_delta", 0.0)))
    new_mwh = state["battery_mwh"] + wh_delta_mwh
    if new_mwh < 0:
        return ("REJECTED", "ERR_INSUFFICIENT_POWER", None, state)

    nxt = dict(state)
    nxt["current_node"] = dest
    nxt["battery_mwh"] = min(nxt["battery_cap_mwh"], new_mwh)
    nxt["carried_g"] = max(0, new_mass_g)
    slot_order = ["DAWN", "DAY", "DUSK", "NIGHT"]
    slot_cost = int(verb.get("slot_cost", 0))
    if slot_cost > 0:
        idx = slot_order.index(nxt["time_slot"]) if nxt["time_slot"] in slot_order else 0
        total = idx + slot_cost
        nxt["day"] += total // 4
        nxt["time_slot"] = slot_order[total % 4]
    for eff in verb.get("effects", []):
        try:
            apply_effect(eff, nxt)
        except ValueError:
            return ("REJECTED", "ERR_UNKNOWN_OPERATOR", None, state)
    event_payload = {
        "verb_id": verb["verb_id"],
        "from_scene": verb["from_scene"],
        "to_scene": dest,
        "wh_delta_mwh": wh_delta_mwh,
        "kg_delta_g": to_g(float(verb.get("kg_delta", 0.0))),
    }
    return ("OK", None, event_payload, nxt)


def check_schema_and_provenance(data: Dict[str, Any]) -> Tuple[List[Finding], Dict[str, Any]]:
    findings: List[Finding] = []
    vars_ = data.get("variables", {})
    verbs = data.get("verbs_and_transitions", [])
    unspecified = []
    conflicting = []
    regions_seen = set()
    for name, spec in vars_.items():
        regions_seen.add(spec.get("region"))
        st = spec.get("status")
        if st == "unspecified":
            unspecified.append(name)
            findings.append(Finding(
                check_id="INV-S5",
                severity="P0" if any(d in ("DT-SIM-01", "DT-SIM-05") for d in spec.get("linked_dt_ids", [])) else "P1",
                category="unspecified_variable",
                summary=f"Variable {name} ({spec.get('region')}) is UNSPECIFIED; no silent default substituted",
                linked_dt_ids=spec.get("linked_dt_ids", []),
                provenance=spec.get("provenance", {}).get("note", ""),
            ))
        elif st == "conflicting":
            conflicting.append(name)
            findings.append(Finding(
                check_id="INV-S6",
                severity="P1" if any(d.startswith("DT-SEAM-") for d in spec.get("linked_dt_ids", [])) else "P0",
                category="cross_lane_conflict",
                summary=f"Variable {name} ({spec.get('region')}) has CONFLICTING canonical values across sources",
                linked_dt_ids=spec.get("linked_dt_ids", []),
                provenance=spec.get("provenance", {}).get("note", ""),
            ))

    missing_input = [v["verb_id"] for v in verbs if not v.get("input_schema_defined", False)]
    missing_ux = [v["verb_id"] for v in verbs if not v.get("diegetic_ux_defined", False)]
    if missing_input or missing_ux:
        findings.append(Finding(
            check_id="INV-UX1",
            severity="P1",
            category="missing_input_or_ux_contract",
            summary=f"Verbs missing input schema: {len(missing_input)}/{len(verbs)}; missing diegetic UX: {len(missing_ux)}/{len(verbs)}",
            linked_dt_ids=["DT-SIM-03", "DT-SIM-07"],
            provenance="Declarative verb schema flags",
        ))

    multi_owner_risks = []
    for name, spec in vars_.items():
        if spec.get("status") == "conflicting":
            multi_owner_risks.append({
                "key": name, "kind": "variable_conflict",
                "note": spec.get("provenance", {}).get("note", ""),
            })
    for chk in data.get("cross_lane_checks", []):
        if chk.get("status") == "conflicting":
            multi_owner_risks.append({
                "key": chk["constant_name"], "kind": "cross_lane_conflicting",
                "note": chk.get("note", ""),
            })
            findings.append(Finding(
                check_id=chk["check_id"],
                severity="P1" if any(d.startswith("DT-SEAM-") for d in chk.get("linked_dt_ids", [])) else "P0",
                category="cross_lane_conflicting",
                summary=f"{chk['constant_name']}: {chk.get('note', '')}",
                linked_dt_ids=chk.get("linked_dt_ids", []),
                provenance=json.dumps(chk.get("lane_values", {})),
            ))

    stats = {
        "variables_count": len(vars_),
        "regions_covered": len(regions_seen),
        "unspecified": unspecified,
        "conflicting": conflicting,
        "verbs_count": len(verbs),
        "missing_input_count": len(missing_input),
        "missing_ux_count": len(missing_ux),
        "multi_owner_risks": multi_owner_risks,
    }
    return findings, stats


def check_live_lane_drift(
    data: Dict[str, Any],
    live_lanes_manifest: Optional[Dict[str, Any]],
) -> Tuple[List[Finding], Dict[str, Any]]:
    """Checks slice source_manifest entries against live base lanes AND addenda (v3.1.0).

    Fixes v3.0.0 false-positive DRIFT-01 hits when a slice references an addendum file
    (e.g., 'LANE-E v6 Addendum' or 'LANE-L v7 Addendum') whose Drive ID lives in
    manifest['addenda'] rather than manifest['lanes'].
    """
    findings: List[Finding] = []
    stale_lanes = []
    unlisted_addenda = []
    addenda_checked = 0
    if live_lanes_manifest is not None:
        live = live_lanes_manifest.get("lanes", {})
        addenda_map = live_lanes_manifest.get("addenda", {})
        addenda_ids = {
            str(v.get("drive_id")): k
            for k, v in addenda_map.items()
            if isinstance(v, dict) and v.get("drive_id")
        }
        for entry in data.get("meta", {}).get("source_manifest", []):
            label = str(entry.get("label", ""))
            label_up = label.upper()
            drive_id = str(entry.get("drive_id", ""))

            # Recognize addenda either by label marker or exact ID presence in manifest.addenda
            is_addendum = ("ADDENDUM" in label_up) or (drive_id in addenda_ids)
            if is_addendum:
                addenda_checked += 1
                if drive_id not in addenda_ids:
                    unlisted_addenda.append({
                        "label": label,
                        "slice_drive_id": drive_id,
                    })
                    findings.append(Finding(
                        check_id="DRIFT-02",
                        severity="P2",
                        category="unlisted_addendum_provenance",
                        summary=f"Addendum {label} ({drive_id}) is not listed in live manifest addenda",
                        linked_dt_ids=["DT-GRAD-JBL-01"],
                        provenance=f"manifest captured_at={live_lanes_manifest.get('captured_at_iso','unknown')}",
                    ))
                continue

            m = re.match(r"^(LANE-[A-M])", label_up)
            if not m:
                continue
            lkey = m.group(1)
            if lkey not in live:
                continue
            if live[lkey].get("drive_id") != drive_id:
                stale_lanes.append({
                    "lane": lkey,
                    "slice_drive_id": drive_id,
                    "live_drive_id": live[lkey].get("drive_id"),
                    "live_version": live[lkey].get("version", ""),
                })
                findings.append(Finding(
                    check_id="DRIFT-01",
                    severity="P2",
                    category="stale_lane_provenance",
                    summary=f"{lkey} slice provenance {drive_id} differs from live {live[lkey].get('drive_id')} ({live[lkey].get('version','')})",
                    linked_dt_ids=["DT-GRAD-JBL-01"],
                    provenance=f"manifest captured_at={live_lanes_manifest.get('captured_at_iso','unknown')}",
                ))
    status = (
        "STALE_PROVENANCE"
        if (stale_lanes or unlisted_addenda)
        else ("IN_SYNC" if live_lanes_manifest is not None else "NOT_CHECKED")
    )
    return findings, {
        "drift_check_executed": live_lanes_manifest is not None,
        "drift_status": status,
        "stale_lanes": stale_lanes,
        "addenda_checked": addenda_checked,
        "unlisted_addenda": unlisted_addenda,
    }

def check_machinations_generalized(data: Dict[str, Any]) -> Tuple[List[Finding], Dict[str, Any]]:
    """Generalized source/sink balance handling both Slice 1 and Slice 2+ schemas."""
    findings: List[Finding] = []
    eco = data.get("economy_ticks", {})
    slot_order = eco.get("slot_order", ["DAWN", "DAY", "DUSK", "NIGHT"])
    slot_hours = float(eco.get("slot_hours", 6.0))
    sources = eco.get("sources_w", {})
    sinks = eco.get("sinks_w", {})
    factors = sources.get("slot_solar_factor", {"DAWN": 0.25, "DAY": 1.0, "DUSK": 0.25, "NIGHT": 0.0})

    # Generalized baseline source selection
    if "mmrtg_continuous_w" in sources:
        base_label = "mmrtg_continuous_w"
        base_w = float(sources["mmrtg_continuous_w"])
        solar_peak_w = float(sources.get("damaged_solar_peak_w", 0.0))
    elif "mmrtg_floor_35yr_w" in sources:
        base_label = "mmrtg_floor_35yr_w"
        base_w = float(sources["mmrtg_floor_35yr_w"])
        solar_peak_w = float(sources.get("rosa_solar_storm_025x_w", sources.get("rosa_solar_clear_w", 0.0)))
    else:
        base_label = "fallback_0w"
        base_w = 0.0
        solar_peak_w = 0.0

    # Generalized idle sink selection
    if "pod_idle_w" in sinks:
        idle_label = "pod_idle_w"
        idle_w = float(sinks["pod_idle_w"])
        heater_w = float(sinks.get("cold_heater_below_0c_w", 0.0))
    elif "act1_idle_cap_w" in sinks:
        idle_label = "act1_idle_cap_w"
        idle_w = float(sinks["act1_idle_cap_w"])
        heater_w = 0.0
    else:
        idle_label = "fallback_0w"
        idle_w = 0.0
        heater_w = 0.0

    night_mode_a_w = sinks.get("mode_a_bare_sleep_watchdog_w")
    declared_auto_shed_slots = sinks.get("auto_shed_slots")
    auto_shed_slot_set = set(declared_auto_shed_slots) if isinstance(declared_auto_shed_slots, list) else {"NIGHT"}
    has_explicit_mode_a = night_mode_a_w is not None and sinks.get("night_auto_shed_mode") == "MODE_A_BARE_SLEEP_WATCHDOG"
    slots = []
    deficit_slots = []
    for sl in slot_order:
        supply_w = base_w + solar_peak_w * float(factors.get(sl, 0.0))
        if has_explicit_mode_a and sl in auto_shed_slot_set:
            slot_idle_w = float(night_mode_a_w)
            slot_heater_w = 0.0  # Mode A bare-sleep watchdog keeps heater OFF
            slot_mode = "MODE_A_BARE_SLEEP_WATCHDOG"
        else:
            slot_idle_w = idle_w
            slot_heater_w = heater_w
            slot_mode = "ACTIVE"
        net_mild_w = supply_w - slot_idle_w
        net_cold_w = supply_w - (slot_idle_w + slot_heater_w)
        slots.append({
            "slot": sl,
            "mode": slot_mode,
            "supply_w": round(supply_w, 2),
            "net_mild_w": round(net_mild_w, 2),
            "net_mild_wh": round(net_mild_w * slot_hours, 2),
            "net_cold_w": round(net_cold_w, 2),
            "net_cold_wh": round(net_cold_w * slot_hours, 2),
        })
        if net_mild_w < 0.0 or net_cold_w < 0.0:
            deficit_slots.append(sl)

    if deficit_slots:
        findings.append(Finding(
            check_id="MACH-01",
            severity="P0",
            category="power_slot_deficit",
            summary=f"Net negative power balance in slot(s) {deficit_slots} using {base_label} ({base_w} W) vs {idle_label} ({idle_w} W)",
            linked_dt_ids=["DT-SIM-02"],
            provenance="Generalized Machinations tick check",
        ))

    return findings, {
        "slot_hours": slot_hours,
        "base_source_key": base_label,
        "idle_sink_key": idle_label,
        "base_source_w": base_w,
        "idle_sink_w": idle_w,
        "deficit_slots": deficit_slots,
        "slots": slots,
    }


def _load_power_thermal_spec() -> Dict[str, Any]:
    try:
        from sim.constants import load_constants
    except ImportError:
        repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        if repo_root not in sys.path:
            sys.path.insert(0, repo_root)
        from sim.constants import load_constants
    return load_constants().power_thermal_spec()


def check_dt_rip_pwr_contracts() -> Tuple[List[Finding], Dict[str, Any]]:
    """Verify exact DT-RIP-PWR-01..03 math invariants from SSOT constants."""
    pts = _load_power_thermal_spec()
    bol = float(pts["mmrtg_bol_w"])
    pu_only = round(bol * (0.5 ** (35.0 / 87.7)), 2)
    emmrtg = round(bol * ((1.0 - 0.025) ** 35.0), 2)
    nasa_floor = round(bol * ((1.0 - 0.048) ** 35.0), 2)
    idle_cap = float(pts["mode_a_bare_sleep_watchdog_max_w"])
    margin_w = round(nasa_floor - idle_cap, 2)
    rosa_clear = 1200.0
    derates = {
        "clear_100": round(rosa_clear * 1.00, 1),
        "haze_065": round(rosa_clear * 0.65, 1),
        "twilight_040": round(rosa_clear * 0.40, 1),
        "storm_025": round(rosa_clear * 0.25, 1),
    }
    pack_mwh = to_mwh(float(pts["battery_capacity_wh"]))
    reserve_floor_mwh = to_mwh(float(pts["zone_7b_entry_floor_wh"]))
    cold_sag = {
        "+20C": {"usable_mwh": pack_mwh, "discretionary_mwh": pack_mwh - reserve_floor_mwh},
        "-15C": {"usable_mwh": int(round(pack_mwh * 0.68)), "discretionary_mwh": int(round(pack_mwh * 0.68)) - reserve_floor_mwh},
        "-20C": {"usable_mwh": int(round(pack_mwh * 0.60)), "discretionary_mwh": int(round(pack_mwh * 0.60)) - reserve_floor_mwh},
        "-40C": {"usable_mwh": int(round(pack_mwh * 0.45)), "discretionary_mwh": int(round(pack_mwh * 0.45)) - reserve_floor_mwh},
    }
    findings: List[Finding] = []
    if margin_w <= 0:
        findings.append(Finding(
            check_id="PWR-01", severity="P0", category="mmrtg_floor_deficit",
            summary=f"35-yr NASA MMRTG floor {nasa_floor} W fails to cover {idle_cap} W idle cap",
            linked_dt_ids=["DT-RIP-PWR-01"], provenance="assets/constants.json power_thermal_spec",
        ))
    if any(v["discretionary_mwh"] <= 0 for v in cold_sag.values()):
        findings.append(Finding(
            check_id="PWR-03", severity="P0", category="cold_sag_floor_breach",
            summary=f"Cold ohmic sag eliminates discretionary budget above {reserve_floor_mwh} mWh Tier 4 reserve floor",
            linked_dt_ids=["DT-RIP-PWR-03"], provenance="assets/constants.json power_thermal_spec",
        ))
    return findings, {
        "dt_rip_pwr_01_mmrtg_35yr_w": {"bol": bol, "pu238_only": pu_only, "emmrtg": emmrtg, "nasa_floor": nasa_floor, "margin_over_18w": margin_w},
        "dt_rip_pwr_02_rosa_derate_w": derates,
        "dt_rip_pwr_03_cold_sag_mwh": cold_sag,
        "tier4_reserve_floor_mwh": reserve_floor_mwh,
    }


def check_greenfield_hooks(data: Dict[str, Any]) -> Dict[str, Any]:
    """Minimal hook checks for DT-GF-01 and DT-GF-02 so future slices automatically surface them."""
    vars_ = data.get("variables", {})
    meta = data.get("meta", {})
    has_loop_partition = any("loop_reset" in k or "persists_across_loop" in str(v) for k, v in vars_.items())
    has_claim_provenance = any("claim_evidence" in k or "belief_vs_truth" in k or "epistemic" in k for k, v in vars_.items())
    has_conduit_backpressure = any("conduit" in k or "backpressure" in k for k, v in vars_.items())
    has_symbiont_edge = any("symbiont" in k for k, v in vars_.items())
    has_shelter_clock = any("shelter_seal" in k or "shelter_phase" in k for k, v in vars_.items())
    return {
        "slice_id": meta.get("slice_id"),
        "DT-GF-01": {
            "loop_reset_partition_present": has_loop_partition,
            "claim_evidence_provenance_present": has_claim_provenance,
            "status": "WIRED" if (has_loop_partition and has_claim_provenance) else "HOOK_PENDING_SPEC",
        },
        "DT-GF-02": {
            "conduit_backpressure_present": has_conduit_backpressure,
            "symbiont_transfer_edge_present": has_symbiont_edge,
            "shelter_seal_clock_present": has_shelter_clock,
            "status": "WIRED" if (has_conduit_backpressure and has_symbiont_edge and has_shelter_clock) else "HOOK_PENDING_SPEC",
        },
    }




def check_unguarded_wh_verbs(
    data: Dict[str, Any],
) -> Tuple[List[Finding], List[Dict[str, Any]]]:
    """BAT-GUARD-01 (ERR_UNGUARDED_WH_VERB): flag any verb with wh_delta < 0 lacking
    a battery_wh >=/> precondition OR an explicit failure_edge to a valid scene."""
    scenes = data.get("scenes_and_nodes", {})
    verbs = data.get("verbs_and_transitions", [])
    unguarded: List[Dict[str, Any]] = []
    for v in verbs:
        wh_delta = float(v.get("wh_delta", 0.0) or 0.0)
        if wh_delta >= 0.0:
            continue
        vid = str(v.get("verb_id") or v.get("id") or "UNKNOWN_VERB")
        pre = v.get("preconditions", [])
        has_bat_guard = False
        if isinstance(pre, list):
            for expr in pre:
                if isinstance(expr, str) and re.search(r"\bbattery_wh\s*(>=|>)", expr):
                    has_bat_guard = True
                    break
        elif isinstance(pre, dict):
            if "battery_wh" in pre:
                has_bat_guard = True
        fe = v.get("failure_edge")
        has_valid_failure_edge = False
        if isinstance(fe, str) and fe.strip():
            has_valid_failure_edge = (fe in scenes) if scenes else True
        elif isinstance(fe, dict):
            target = fe.get("to_scene") or fe.get("target") or fe.get("node_id")
            if isinstance(target, str) and target.strip():
                has_valid_failure_edge = (target in scenes) if scenes else True
        if not has_bat_guard and not has_valid_failure_edge:
            unguarded.append({
                "verb_id": vid,
                "wh_delta": wh_delta,
                "from_scene": v.get("from_scene"),
                "to_scene": v.get("to_scene"),
            })
    findings: List[Finding] = []
    if unguarded:
        labels = [f"{u['verb_id']}({u['wh_delta']}Wh)" for u in unguarded]
        findings.append(Finding(
            check_id="BAT-GUARD-01",
            severity="P2",
            category="unguarded_wh_verb",
            summary=(
                f"ERR_UNGUARDED_WH_VERB: {len(unguarded)} verb(s) with wh_delta < 0 lack "
                f"battery_wh precondition or valid failure_edge: {', '.join(labels)}"
            ),
            linked_dt_ids=["DT-SIM-02", "DT-SIM-04"],
            provenance="Static battery guard audit (ERR_UNGUARDED_WH_VERB, v3.8.0)",
        ))
    return findings, unguarded


def _collect_key_values(obj: Any, target_keys: set, acc: Dict[str, List[Tuple[str, Any]]], path: str = "$") -> None:
    if isinstance(obj, dict):
        for k, v in obj.items():
            cur_path = f"{path}.{k}"
            if k in target_keys:
                acc.setdefault(k, []).append((cur_path, v))
            _collect_key_values(v, target_keys, acc, cur_path)
    elif isinstance(obj, list):
        for idx, item in enumerate(obj):
            _collect_key_values(item, target_keys, acc, f"{path}[{idx}]")


def _extract_scalar_default(val: Any) -> Any:
    if isinstance(val, dict):
        for dk in ("default", "value", "initial"):
            if dk in val and not isinstance(val[dk], (dict, list)):
                return val[dk]
        return None
    if isinstance(val, (int, float, str, bool)):
        return val
    return None


def check_ssot_parity(
    data: Dict[str, Any],
    ssot_path: Optional[str],
) -> Tuple[List[Finding], Dict[str, Any]]:
    """SSOT-PARITY-01 (ERR_SSOT_CONSTANT_DRIFT): dynamically load dormant_thread_ssot.py
    and verify matching keys in slice JSON match typed Python class values."""
    if not ssot_path:
        return [], {"ssot_checked": False, "drifts": []}
    if not os.path.exists(ssot_path):
        f = Finding(
            check_id="SSOT-PARITY-01",
            severity="P2",
            category="ssot_constant_drift",
            summary=f"ERR_SSOT_CONSTANT_DRIFT: ssot module not found at {ssot_path}",
            linked_dt_ids=["DT-SIM-01"],
            provenance="Dynamic SSOT parity gate (ERR_SSOT_CONSTANT_DRIFT, v3.8.0)",
        )
        return [f], {"ssot_checked": False, "error": "missing_ssot_path", "drifts": []}

    spec = importlib.util.spec_from_file_location("dormant_thread_ssot_dyn", ssot_path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Unable to load SSOT module spec from {ssot_path}")
    ssot = importlib.util.module_from_spec(spec)
    sys.modules["dormant_thread_ssot_dyn"] = ssot
    spec.loader.exec_module(ssot)

    pt = getattr(ssot, "POWER_THERMAL_SPEC")
    numeric_targets = {
        "damaged_solar_peak_w": float(pt.damaged_solar_peak_w),
        "p_avionics_nominal_w": float(pt.p_avionics_nominal_w),
        "robot_avionics_w": float(pt.p_avionics_nominal_w),
        "zone_7b_entry_floor_wh": float(pt.zone_7b_entry_floor_wh),
    }
    valid_origins = {e.value for e in getattr(ssot, "ManaComputeOrigin")}
    valid_endings = {e.value for e in getattr(ssot, "EndingId")}
    valid_ep_slots = {s.slot_id for s in getattr(ssot, "EP_SLOTS")}

    watched = set(numeric_targets.keys()) | {
        "comm_stage",
        "mana_compute_origin",
        "EP_SLOTS",
        "ep_slots",
        "EndingId",
        "ending_ids",
    }
    found: Dict[str, List[Tuple[str, Any]]] = {}
    _collect_key_values(data, watched, found)
    drifts: List[Dict[str, Any]] = []

    for k, expected in numeric_targets.items():
        for jpath, raw in found.get(k, []):
            scalar = _extract_scalar_default(raw)
            if isinstance(scalar, (int, float)) and not isinstance(scalar, bool):
                if abs(float(scalar) - expected) > 1e-6:
                    drifts.append({"key": k, "path": jpath, "expected": expected, "actual": float(scalar)})

    for jpath, raw in found.get("comm_stage", []):
        if isinstance(raw, dict):
            lo = raw.get("min")
            hi = raw.get("max")
            if lo is not None and isinstance(lo, (int, float)) and lo < 0:
                drifts.append({"key": "comm_stage.min", "path": jpath, "expected": ">= 0", "actual": lo})
            if hi is not None and isinstance(hi, (int, float)) and hi > 3:
                drifts.append({"key": "comm_stage.max", "path": jpath, "expected": "<= 3", "actual": hi})

    for jpath, raw in found.get("mana_compute_origin", []):
        scalar = _extract_scalar_default(raw)
        if isinstance(scalar, str) and scalar not in valid_origins:
            drifts.append({"key": "mana_compute_origin", "path": jpath, "expected": sorted(valid_origins), "actual": scalar})

    for ek in ("EP_SLOTS", "ep_slots"):
        for jpath, raw in found.get(ek, []):
            if isinstance(raw, list):
                ids = []
                for item in raw:
                    if isinstance(item, str):
                        ids.append(item)
                    elif isinstance(item, dict) and isinstance(item.get("slot_id"), str):
                        ids.append(item["slot_id"])
                bad = [i for i in ids if i not in valid_ep_slots]
                if bad:
                    drifts.append({"key": ek, "path": jpath, "expected": sorted(valid_ep_slots), "actual": bad})

    for endk in ("EndingId", "ending_ids"):
        for jpath, raw in found.get(endk, []):
            if isinstance(raw, list):
                bad = [x for x in raw if isinstance(x, str) and x not in valid_endings]
                if bad:
                    drifts.append({"key": endk, "path": jpath, "expected": sorted(valid_endings), "actual": bad})

    findings: List[Finding] = []
    if drifts:
        labels = [f"{d['key']}({d['actual']}!={d['expected']})" for d in drifts]
        findings.append(Finding(
            check_id="SSOT-PARITY-01",
            severity="P2",
            category="ssot_constant_drift",
            summary=(
                f"ERR_SSOT_CONSTANT_DRIFT: {len(drifts)} constant mismatch(es) vs {os.path.basename(ssot_path)}: "
                f"{', '.join(labels)}"
            ),
            linked_dt_ids=["DT-SIM-01", "DT-SIM-02"],
            provenance="Dynamic SSOT parity gate (ERR_SSOT_CONSTANT_DRIFT, v3.8.0)",
        ))
    return findings, {
        "ssot_checked": True,
        "ssot_path": ssot_path,
        "ssot_schema_version": getattr(ssot, "SSOT_SCHEMA_VERSION", None),
        "drift_count": len(drifts),
        "drifts": drifts,
    }

def check_undeclared_precondition_vars(
    data: Dict[str, Any],
    init_state: Dict[str, Any],
) -> Tuple[List[Finding], List[Dict[str, str]]]:
    """Static audit (ERR_UNDECLARED_PRECONDITION_VAR): flag verb precondition identifiers
    not declared in slice variables, initial fixed state, or any verb effect LHS."""
    reserved = {"true", "false", "null", "none", "and", "or", "not", "in", "is"}
    known: set = set(init_state.keys()) | set(data.get("variables", {}).keys())
    verbs = data.get("verbs_and_transitions", [])
    for v in verbs:
        for eff in v.get("effects", []):
            if isinstance(eff, str):
                m_eff = re.match(r"^\s*([A-Za-z_][A-Za-z0-9_]*)\s*([+-]?=)", eff)
                if m_eff:
                    known.add(m_eff.group(1))
    missing: List[Dict[str, str]] = []
    for v in verbs:
        vid = str(v.get("verb_id") or v.get("id") or "UNKNOWN_VERB")
        pre = v.get("preconditions", [])
        if isinstance(pre, list):
            for expr in pre:
                if isinstance(expr, str):
                    m = re.match(r"^\s*([A-Za-z_][A-Za-z0-9_]*)\s*(==|!=|>=|<=|>|<|in\b)", expr)
                    if m:
                        tok = m.group(1)
                        if tok.lower() not in reserved and tok not in known:
                            missing.append({"verb_id": vid, "variable": tok, "expr": expr})
        elif isinstance(pre, dict):
            for k in pre.keys():
                if k not in known:
                    missing.append({"verb_id": vid, "variable": str(k), "expr": f"{k} (dict)"})
    findings: List[Finding] = []
    if missing:
        unique_pairs = sorted({f"{m['verb_id']}:{m['variable']}" for m in missing})
        findings.append(Finding(
            check_id="SCHEMA-PRE-01",
            severity="P2",
            category="undeclared_precondition_var",
            summary=(
                f"ERR_UNDECLARED_PRECONDITION_VAR: {len(missing)} precondition reference(s) use "
                f"undeclared/unwritten variable(s): {', '.join(unique_pairs)}"
            ),
            linked_dt_ids=["DT-SIM-01", "DT-SIM-02"],
            provenance="Static precondition variable audit (ERR_UNDECLARED_PRECONDITION_VAR, v3.7.0)",
        ))
    return findings, missing

def check_effect_syntax(
    data: Dict[str, Any],
    init_state: Dict[str, Any],
) -> Tuple[List[Finding], List[Dict[str, str]]]:
    """Static EFFECT-PARSE-01 P0 check: verify every verb effect parses cleanly."""
    bad: List[Dict[str, str]] = []
    for v in data.get("verbs_and_transitions", []):
        vid = str(v.get("verb_id") or v.get("id") or "UNKNOWN_VERB")
        for eff in v.get("effects", []):
            probe = dict(init_state)
            if not isinstance(eff, str):
                bad.append({"verb_id": vid, "effect": repr(eff), "error": "EFFECT-PARSE-01: non-string effect"})
                continue
            try:
                apply_effect(eff, probe)
            except ValueError as exc:
                bad.append({"verb_id": vid, "effect": eff, "error": str(exc)})
    findings: List[Finding] = []
    if bad:
        labels = [f"{b['verb_id']}:{b['effect']}" for b in bad]
        findings.append(Finding(
            check_id="EFFECT-PARSE-01",
            severity="P0",
            category="unparsed_effect",
            summary=f"EFFECT-PARSE-01: {len(bad)} unparsed effect(s): {', '.join(labels)}",
            linked_dt_ids=["DT-SIM-01", "DT-SIM-02"],
            provenance="Static effect syntax audit (EFFECT-PARSE-01)",
        ))
    return findings, bad


def run_hsg_and_bots(
    data: Dict[str, Any],
    spare_bodies: int,
    seed: int,
    override_start_wh: Optional[float] = None,
    max_states: int = 400,
) -> Tuple[List[Finding], Dict[str, Any]]:
    """Generalized HSG/BFS reachability + 4 automated bot policies."""
    findings: List[Finding] = []
    scenes = data.get("scenes_and_nodes", {})
    verbs = data.get("verbs_and_transitions", [])
    start_node = resolve_start_node(data)
    target_exit = str(data["meta"]["target_exit_node"])

    init_state = build_initial_fixed_state(data, spare_bodies=spare_bodies, override_start_wh=override_start_wh)
    _pre_var_findings, _pre_var_missing = check_undeclared_precondition_vars(data, init_state)
    findings.extend(_pre_var_findings)
    _eff_findings, _eff_bad = check_effect_syntax(data, init_state)
    findings.extend(_eff_findings)
    # Build verb index by from_scene
    by_from: Dict[str, List[Dict[str, Any]]] = {}
    for v in verbs:
        by_from.setdefault(v["from_scene"], []).append(v)

    # Check non-terminal dead-end nodes in graph topology
    dead_ends = []
    for nid, sc in scenes.items():
        if not sc.get("is_terminal", False):
            outs = [v for v in by_from.get(nid, []) if v["to_scene"] != nid]
            if not outs and not sc.get("exits"):
                dead_ends.append(nid)

    if dead_ends:
        findings.append(Finding(
            check_id="INV-L1",
            severity="P0",
            category="dead_end_no_recovery",
            summary=f"Non-terminal dead-end nodes with zero outgoing transitions: {dead_ends}",
            linked_dt_ids=["DT-SIM-04"],
            provenance="HSG topology check",
        ))

    base_state_keys = {
        "schema_version",
        "slice_id",
        "current_node",
        "day",
        "time_slot",
        "ambient_dc",
        "battery_mwh",
        "battery_cap_mwh",
        "reserve_floor_mwh",
        "carried_g",
        "dry_mass_g",
        "spare_bodies_alive",
        "act_2_boundary_crossed",
        "has_unresolved_critical_entry",
        "zone_0_quarantine_decoded",
        "apex_displacement_flag",
        "forensic_ledger_bps",
        "rune_vm_mastery_tier",
        "faraday_bps",
        "fc_chassis_wear_bps",
        "mana_compute_origin",
        "fc_catalyst_type",
        "boundary_contact_mode",
        "relay_tx_mode",
    }
    dynamic_keys = sorted(k for k in init_state.keys() if k not in base_state_keys)

    # BFS on compressed state key including dynamic slice variables
    def skey(st: Dict[str, Any]) -> Tuple[Any, ...]:
        dyn_vals = tuple(st.get(k) for k in dynamic_keys)
        return (
            st["current_node"],
            st["battery_mwh"] // 5000,
            st["act_2_boundary_crossed"],
            st["has_unresolved_critical_entry"],
            st["apex_displacement_flag"],
            st["spare_bodies_alive"],
        ) + dyn_vals

    def _bfs_reachability(start_state: Dict[str, Any]) -> Dict[str, Any]:
        q: deque = deque([(dict(start_state), [])])
        vis = {skey(start_state): dict(start_state)}
        adj_map: Dict[Tuple[Any, ...], List[Tuple[Any, ...]]] = {}
        rev_map: Dict[Tuple[Any, ...], List[Tuple[Any, ...]]] = {}
        c_path: Optional[List[str]] = None
        c_end: Dict[str, Any] = dict(start_state)
        e_keys = set()
        while q and len(vis) < max_states:
            cur, path = q.popleft()
            ck = skey(cur)
            adj_map.setdefault(ck, [])
            if cur["current_node"] == target_exit:
                e_keys.add(ck)
                if c_path is None:
                    c_path = path
                    c_end = cur
            for v in by_from.get(cur["current_node"], []):
                status, _err, _ev, nxt = apply_verb_atomic(cur, v, scenes)
                if status != "OK":
                    continue
                nk = skey(nxt)
                adj_map[ck].append(nk)
                rev_map.setdefault(nk, []).append(ck)
                if nk not in vis:
                    vis[nk] = nxt
                    q.append((nxt, path + [v["verb_id"]]))
        return {
            "visited": vis,
            "adj": adj_map,
            "rev_adj": rev_map,
            "coop_path": c_path,
            "coop_end_state": c_end,
            "exit_keys": e_keys,
            "exit_reachable": len(e_keys) > 0,
            "truncated": bool(q),
        }

    bfs_res = _bfs_reachability(init_state)
    visited = bfs_res["visited"]
    adj = bfs_res["adj"]
    rev_adj = bfs_res["rev_adj"]
    coop_path = bfs_res["coop_path"]
    coop_end_state = bfs_res["coop_end_state"]
    exit_keys = bfs_res["exit_keys"]
    exit_reachable = bfs_res["exit_reachable"]
    truncated = bfs_res["truncated"]
    if truncated:
        findings.append(Finding(
            check_id="HSG-TRUNCATED",
            severity="P1",
            category="bfs_truncated",
            summary=f"HSG BFS truncated at max_states={max_states} with remaining queue entries",
            linked_dt_ids=["DT-SIM-01", "DT-SIM-02"],
            provenance="Generalized HSG/BFS reachability",
        ))
    if not exit_reachable:
        findings.append(Finding(
            check_id="INV-L2",
            severity="P0",
            category="exit_unreachable",
            summary=f"Target exit node {target_exit} is unreachable from start node {start_node} (spare_bodies={spare_bodies})",
            linked_dt_ids=["DT-SIM-01", "DT-SIM-02"],
            provenance="Generalized HSG/BFS reachability",
        ))

    # Backward BFS from exit states to find implicitly failed states
    can_reach_exit = set(exit_keys)
    rq = deque(exit_keys)
    while rq:
        u = rq.popleft()
        for p in rev_adj.get(u, []):
            if p not in can_reach_exit:
                can_reach_exit.add(p)
                rq.append(p)
    failed_states = [visited[k] for k in visited if k not in can_reach_exit]
    failed_nodes = sorted({s["current_node"] for s in failed_states})
    if failed_states:
        raw_scenes = data.get("scenes_and_nodes", {})
        terminal_set = set()
        if isinstance(raw_scenes, dict):
            for sk, sv in raw_scenes.items():
                if str(sk).startswith("N-END-") or (isinstance(sv, dict) and (sv.get("is_terminal") or sv.get("node_type") == "ending")):
                    terminal_set.add(sk)
        elif isinstance(raw_scenes, list):
            for sv in raw_scenes:
                if isinstance(sv, dict):
                    nid = sv.get("node_id") or sv.get("id")
                    if nid and (str(nid).startswith("N-END-") or sv.get("is_terminal") or sv.get("node_type") == "ending"):
                        terminal_set.add(nid)
        for nid in failed_nodes:
            if str(nid).startswith("N-END-"):
                terminal_set.add(nid)
        terminal_failed = [nid for nid in failed_nodes if nid in terminal_set]
        non_terminal_failed = [nid for nid in failed_nodes if nid not in terminal_set]
        findings.append(Finding(
            check_id="INV-L3",
            severity="P1" if exit_reachable else "P0",
            category="implicitly_failed_states",
            summary=(
                f"{len(failed_states)}/{len(visited)} HSG states have zero path to {target_exit}; "
                f"non_terminal_scenes: {non_terminal_failed}; terminal_scenes: {terminal_failed}"
            ),
            linked_dt_ids=["DT-SIM-02", "DT-SIM-04"],
            provenance="HSG backward reachability (v3.5.0 terminal-separated)",
        ))

    # Bot 2: resource_starved (lowest possible battery / stress verb)
    starved = dict(init_state)
    starved_trace: List[str] = []
    for _ in range(4):
        cands = [v for v in by_from.get(starved["current_node"], []) if float(v.get("wh_delta", 0.0)) < 0]
        if not cands:
            break
        cands.sort(key=lambda x: float(x.get("wh_delta", 0.0)))
        st, _err, _ev, nxt = apply_verb_atomic(starved, cands[0], scenes)
        if st != "OK":
            break
        starved = nxt
        starved_trace.append(cands[0]["verb_id"])
    # Check if starved can recover using any verb from current node
    can_recover = any(
        apply_verb_atomic(starved, v, scenes)[0] == "OK" and v["to_scene"] != starved["current_node"]
        for v in by_from.get(starved["current_node"], [])
    )
    starved_soft_locked = (starved["current_node"] != target_exit) and (not can_recover)

    # Bot 3: adversarial_mash using deterministic PRNG substream
    adv = dict(init_state)
    adv_trace: List[str] = []
    unguarded_hits = 0
    master_seed_hex = f"{seed:012x}"
    for t in range(1, 9):
        cands = by_from.get(adv["current_node"], [])
        if not cands:
            break
        idx = prng_substream(master_seed_hex, "WORLD", t, 0) % len(cands)
        chosen = cands[idx]
        st, err, _ev, nxt = apply_verb_atomic(adv, chosen, scenes)
        if st == "OK":
            adv = nxt
            adv_trace.append(chosen["verb_id"])
        elif err == "ERR_ACT_GATE_VIOLATION":
            unguarded_hits += 1

    # Bot 4: origin_matrix (independent per-origin BFS)
    origin_results = {}
    for orig in ("PLAYER_FULL", "PLAYER_PARTIAL", "PREDECESSOR_SEEDED"):
        ost = dict(init_state)
        ost["mana_compute_origin"] = orig
        obfs = _bfs_reachability(ost)
        origin_results[orig] = {
            "reached_exit": obfs["exit_reachable"],
            "start_node": start_node,
            "end_wh": round(obfs["coop_end_state"]["battery_mwh"] / 1000.0, 2),
            "states_explored": len(obfs["visited"]),
            "truncated": obfs["truncated"],
            "mana_compute_origin": orig,
        }

    hsg = {
        "start_node": start_node,
        "target_exit": target_exit,
        "spare_bodies_alive": spare_bodies,
        "states_explored": len(visited),
        "max_states": max_states,
        "truncated": truncated,
        "exit_reachable": exit_reachable,
        "dead_end_nodes": dead_ends,
        "implicitly_failed_state_count": len(failed_states),
        "implicitly_failed_nodes": failed_nodes,
        "initial_state_hash_sha256": canonical_state_digest(init_state),
        "cooperative_end_hash_sha256": canonical_state_digest(coop_end_state),
    }
    bots = {
        "cooperative": {
            "reached_exit": exit_reachable,
            "end_node": coop_end_state["current_node"],
            "end_wh": round(coop_end_state["battery_mwh"] / 1000.0, 2),
            "end_kg": round(coop_end_state["carried_g"] / 1000.0, 2),
            "trace": coop_path or [],
        },
        "resource_starved": {
            "reached_exit": starved["current_node"] == target_exit,
            "end_node": starved["current_node"],
            "end_wh": round(starved["battery_mwh"] / 1000.0, 2),
            "soft_locked": starved_soft_locked,
            "trace": starved_trace,
        },
        "adversarial_mash": {
            "seed": seed,
            "unguarded_edge_hits": unguarded_hits,
            "end_node": adv["current_node"],
            "end_wh": round(adv["battery_mwh"] / 1000.0, 2),
            "trace": adv_trace,
        },
        "origin_matrix": origin_results,
    }
    return findings, {"hsg": hsg, "bots": bots}


def write_events_and_replay(
    data: Dict[str, Any],
    trace: List[str],
    spare_bodies: int,
    seed: int,
    events_path: str,
    override_start_wh: Optional[float] = None,
) -> Dict[str, Any]:
    """Emit append-only events.jsonl for a trace and verify deterministic replay SHA-256."""
    scenes = data.get("scenes_and_nodes", {})
    verb_map = {v["verb_id"]: v for v in data.get("verbs_and_transitions", [])}
    state = build_initial_fixed_state(data, spare_bodies=spare_bodies, override_start_wh=override_start_wh)
    master_seed_hex = f"{seed:012x}"
    lines = []
    seen_keys = set()
    for pos, vid in enumerate(trace, start=1):
        verb = verb_map[vid]
        idem_key = hashlib.sha256(f"{master_seed_hex}:{pos}:{vid}".encode("utf-8")).hexdigest()[:16]
        status, err, payload, nxt = apply_verb_atomic(state, verb, scenes, seen_keys, idem_key)
        if status != "OK" or payload is None:
            raise RuntimeError(f"Trace step {pos} ({vid}) failed unexpectedly: {err}")
        seen_keys.add(idem_key)
        state = nxt
        ev = {
            "schema_version": SCHEMA_VERSION,
            "branch_id": "main",
            "stream_pos": pos,
            "parent_pos": pos - 1,
            "idempotency_key": idem_key,
            "event_type": "VerbApplied",
            "scope": "world",
            "prng_world_u64": f"{prng_substream(master_seed_hex, 'WORLD', pos, 0):016x}",
            "payload": payload,
            "state_hash_sha256": canonical_state_digest(state),
        }
        lines.append(json.dumps(ev, sort_keys=True, separators=(",", ":")))

    with open(events_path, "w", encoding="utf-8") as f:
        for ln in lines:
            f.write(ln + "\n")

    return replay_events_file(data, events_path, spare_bodies=spare_bodies, override_start_wh=override_start_wh)


def replay_events_file(
    data: Dict[str, Any],
    events_path: str,
    spare_bodies: int,
    override_start_wh: Optional[float] = None,
) -> Dict[str, Any]:
    """Fixed --replay-log: reads append-only events.jsonl, checks monotonic stream_pos & schema_version, verifies digest."""
    scenes = data.get("scenes_and_nodes", {})
    verb_map = {v["verb_id"]: v for v in data.get("verbs_and_transitions", [])}
    state = build_initial_fixed_state(data, spare_bodies=spare_bodies, override_start_wh=override_start_wh)
    expected_pos = 1
    seen_keys = set()
    command_history: List[str] = []
    with open(events_path, "r", encoding="utf-8") as f:
        for raw in f:
            raw = raw.strip()
            if not raw:
                continue
            ev = json.loads(raw)
            if ev.get("schema_version") != SCHEMA_VERSION:
                return {"ok": False, "error_code": "ERR_SCHEMA_MISMATCH", "stream_pos": expected_pos}
            if ev.get("stream_pos") != expected_pos:
                return {"ok": False, "error_code": "ERR_STALE_STREAM_POS", "stream_pos": expected_pos}
            vid = ev["payload"]["verb_id"]
            if vid not in verb_map:
                return {"ok": False, "error_code": "ERR_UNKNOWN_OPERATOR", "verb_id": vid}
            st, err, _pl, nxt = apply_verb_atomic(state, verb_map[vid], scenes, seen_keys, ev.get("idempotency_key"))
            if st != "OK":
                return {"ok": False, "error_code": err, "verb_id": vid}
            seen_keys.add(ev.get("idempotency_key"))
            state = nxt
            actual_hash = canonical_state_digest(state)
            if actual_hash != ev.get("state_hash_sha256"):
                return {"ok": False, "error_code": "ERR_SCHEMA_MISMATCH", "detail": "state_hash_sha256 mismatch"}
            command_history.append(vid)
            expected_pos += 1

    return {
        "ok": True,
        "events_replayed": len(command_history),
        "command_history": command_history,
        "final_node": state["current_node"],
        "final_battery_mwh": state["battery_mwh"],
        "final_state_hash_sha256": canonical_state_digest(state),
    }


def render_ascii_zone_map(data: Dict[str, Any], map_schema: Dict[str, Any], active_node: str) -> str:
    w = int(map_schema["dimensions"]["zone_map"]["width"])
    h = int(map_schema["dimensions"]["zone_map"]["height"])
    grid = [[" " for _ in range(w)] for _ in range(h)]
    # Border with allowed 7-bit ASCII only
    for x in range(w):
        grid[0][x] = "="
        grid[h - 1][x] = "="
    for y in range(h):
        grid[y][0] = ":"
        grid[y][w - 1] = ":"
    grid[0][0] = grid[0][w - 1] = grid[h - 1][0] = grid[h - 1][w - 1] = "+"

    title = f" DORMANT THREAD ZONE MAP ({data['meta']['slice_id'][:24]}) "
    for i, ch in enumerate(title[: w - 4]):
        grid[1][2 + i] = ch
    for x in range(1, w - 1):
        grid[2][x] = "."

    zone_coords = {}
    for z in map_schema["zones"]:
        cx, cy = int(z["col"]), int(z["row"])
        zone_coords[z["zone_id"]] = (cx, cy)
        g = z["default_glyph"]
        if 1 <= cy < h - 1 and 1 <= cx < w - 1:
            grid[cy][cx] = g
            lbl = z["label"]
            for i, ch in enumerate(lbl):
                lx = cx + 2 + i
                if 1 <= lx < w - 1 and grid[cy][lx] == " ":
                    grid[cy][lx] = ch

    # Overlay active node with @
    ov = map_schema.get("node_overrides", {}).get(active_node)
    if ov:
        cx, cy = int(ov["col"]), int(ov["row"])
        if 1 <= cy < h - 1 and 1 <= cx < w - 1:
            grid[cy][cx] = "@"

    legend = " @ PLAYER  ! HAZARD  R RELAY  H HUB  * SURVEY  ~ RUMOR  ? UNK "
    for i, ch in enumerate(legend[: w - 2]):
        grid[h - 2][1 + i] = ch

    return "\n".join("".join(row) for row in grid)


def render_ascii_site_map(data: Dict[str, Any], map_schema: Dict[str, Any], active_node: str, state: Dict[str, Any]) -> str:
    if active_node == "N-A1-01" and "site_template_n_a1_01" in map_schema:
        return "\n".join(map_schema["site_template_n_a1_01"])
    w = int(map_schema["dimensions"]["site_map"]["width"])
    h = int(map_schema["dimensions"]["site_map"]["height"])
    lines = [
        "+" + "=" * (w - 2) + "+",
        f": SITE {active_node:<12} DAY {state['day']:<2} {state['time_slot']:<6}".ljust(w - 1) + ":",
        ":" + "." * (w - 2) + ":",
        ":" + " " * (w - 2) + ":",
        ":   [@] PRIME_BODY".ljust(w - 1) + ":",
        f":       {state['battery_mwh']/1000.0:.1f} Wh ({state['battery_mwh']} mWh)".ljust(w - 1) + ":",
        f":       {state['carried_g']/1000.0:.1f}/8.0 kg  ACT2={state['act_2_boundary_crossed']}".ljust(w - 1) + ":",
        ":" + " " * (w - 2) + ":",
        f":   SPARES: {state['spare_bodies_alive']}  TEMP: {state['ambient_dc']/10.0:.1f} C".ljust(w - 1) + ":",
        ":" + " " * (w - 2) + ":",
        ":" + " " * (w - 2) + ":",
        ":   EXIT ==> [~] NEXT NODE".ljust(w - 1) + ":",
        f":   TARGET: {data['meta']['target_exit_node']}".ljust(w - 1) + ":",
        ": ENTITIES: @ PRIME_BODY".ljust(w - 1) + ":",
        "+" + "=" * (w - 2) + "+",
    ]
    return "\n".join(lines)


def render_markdown_report(result: Dict[str, Any]) -> str:
    lines = [
        f"# Dormant Thread Validator v3 Report: {result['slice_id']}",
        "",
        f"Harness: dt_sim_validator.py v{VALIDATOR_VERSION} (schema {SCHEMA_VERSION}, pre-code spec-gap validator ONLY, zero game engine).",
        f"Slice SHA-256: {result['slice_sha256']}",
        f"Overall Verdict: {result['verdict']}",
        f"Findings Count: {result['counts']['total']} total ({result['counts']['P0']} P0, {result['counts']['P1']} P1, {result['counts']['P2']} P2)",
        f"Start Node: {result['hsg']['start_node']} -> Target Exit: {result['hsg']['target_exit']} (spare_bodies_alive={result['hsg']['spare_bodies_alive']})",
        f"State Hash (initial / coop end): {result['hsg']['initial_state_hash_sha256'][:16]} / {result['hsg']['cooperative_end_hash_sha256'][:16]}",
        "",
        "## 1. Schema, Provenance, and Drift Summary",
        f"- Variables audited: {result['schema_stats']['variables_count']} across {result['schema_stats']['regions_covered']}/5 regions",
        f"- UNSPECIFIED variables: {', '.join(result['schema_stats']['unspecified']) or 'NONE'}",
        f"- CONFLICTING variables: {', '.join(result['schema_stats']['conflicting']) or 'NONE'}",
        f"- Lane drift status: {result['drift']['drift_status']} (stale={len(result['drift']['stale_lanes'])})",
        f"- Multi-owner risks flagged: {len(result['schema_stats']['multi_owner_risks'])}",
        "",
        "## 2. Generalized Machinations Power Balance",
        f"- Active keys: source={result['machinations']['base_source_key']} ({result['machinations']['base_source_w']} W), sink={result['machinations']['idle_sink_key']} ({result['machinations']['idle_sink_w']} W)",
        f"- Deficit slots: {', '.join(result['machinations']['deficit_slots']) or 'NONE'}",
    ]
    for s in result["machinations"]["slots"]:
        lines.append(f"- {s['slot']}: supply {s['supply_w']} W, net mild {s['net_mild_w']} W ({s['net_mild_wh']} Wh), net cold {s['net_cold_w']} W ({s['net_cold_wh']} Wh)")
    lines += [
        "",
        "## 3. DT-RIP-PWR-01 to 03 Fixed-Point Checks",
        f"- 35-yr MMRTG: BOL {result['power_contracts']['dt_rip_pwr_01_mmrtg_35yr_w']['bol']} W, Pu-238 {result['power_contracts']['dt_rip_pwr_01_mmrtg_35yr_w']['pu238_only']} W, eMMRTG {result['power_contracts']['dt_rip_pwr_01_mmrtg_35yr_w']['emmrtg']} W, NASA floor {result['power_contracts']['dt_rip_pwr_01_mmrtg_35yr_w']['nasa_floor']} W (margin +{result['power_contracts']['dt_rip_pwr_01_mmrtg_35yr_w']['margin_over_18w']} W)",
        f"- Cold sag Tier 4 floor: {result['power_contracts']['tier4_reserve_floor_mwh']} mWh; -40 C usable {result['power_contracts']['dt_rip_pwr_03_cold_sag_mwh']['-40C']['usable_mwh']} mWh",
        "",
        "## 4. HSG Reachability and 4 Bot Policies",
        f"- States explored: {result['hsg']['states_explored']}, exit reachable: {result['hsg']['exit_reachable']}, dead-ends: {result['hsg']['dead_end_nodes'] or 'NONE'}",
        f"- Implicitly failed states: {result['hsg']['implicitly_failed_state_count']}",
        f"- cooperative: {json.dumps(result['bots']['cooperative'])}",
        f"- resource_starved: {json.dumps(result['bots']['resource_starved'])}",
        f"- adversarial_mash: {json.dumps(result['bots']['adversarial_mash'])}",
        "",
        "## 5. Greenfield Hooks (DT-GF-01 and DT-GF-02)",
        f"- DT-GF-01: {json.dumps(result['greenfield_hooks']['DT-GF-01'])}",
        f"- DT-GF-02: {json.dumps(result['greenfield_hooks']['DT-GF-02'])}",
        "",
        "## 6. Findings",
    ]
    for i, f in enumerate(result["findings"], start=1):
        dt = ", ".join(f["linked_dt_ids"]) or "NONE"
        lines.append(f"{i}. [{f['severity']}] {f['check_id']} ({f['category']}, DT: {dt}): {f['summary']}")
    out = "\n".join(lines) + "\n"
    for sep in BANNED_SEPARATORS:
        if sep in out:
            out = out.replace(sep, "-")
    return out



def check_gm_kit_regression(fixture: Dict[str, Any]) -> Dict[str, Any]:
    """Validate Round 2 Challenger / 15-min GM Kit isolated-lane guards.

    Checks:
      1. Cross-persona zero-leakage & GM-truth vs player-visible isolation (P1..P5).
      2. Mandatory Cold-Resume (P6) 5-field state sheet, PRUNED_DIGEST fiction-vs-bug,
         and [PRE_PLAYER_T0] epoch tagging.
      3. Plain-language fault decoder parity (THM-85 dynamic ETA + DROP TO SHADOW,
         PWR-SHED-1 non-fatal, MEM-CRC "not storage full", Cold Scrub tokens).
      4. Death-Warp Energy Inversion guard (spare net < Prime 310.0 Wh; corpse strip caps).
      5. Dominant-strategy collapse (R5: >=4/5 identical picks at >=3 consecutive points)
         plus 180 s decoupling cooldown, 300 s mana-bleed timer, scan-pulse +2.0 C / 20 s.
      6. Backtracking/recovery turn-count regression (R3: >=2 zero-new-info return turns
         or >3 recovery turns).
      7. Locked humanoid player-body ruling (quadruped banned for player avatar).
    """
    import math as _math

    errors: List[Dict[str, str]] = []
    warnings: List[Dict[str, str]] = []

    def fail(code: str, msg: str) -> None:
        errors.append({"code": code, "message": msg})

    def warn(code: str, msg: str) -> None:
        warnings.append({"code": code, "message": msg})

    # 1. Locked rulings
    lr = fixture.get("locked_rulings", {})
    if lr.get("player_body") != "humanoid_two_arms":
        fail("GM_BODY_RULING", f"Expected humanoid_two_arms, got {lr.get('player_body')}")
    if lr.get("start_mode") != "option_3_mana_inert":
        fail("GM_START_RULING", f"Expected option_3_mana_inert, got {lr.get('start_mode')}")
    if lr.get("mana_pack_decoupling_cooldown_s") != 180:
        fail("GM_R5_DECOUPLE_CD", f"Expected 180 s decoupling cooldown, got {lr.get('mana_pack_decoupling_cooldown_s')}")
    if lr.get("mana_pack_residual_bleed_s") != 300:
        fail("GM_R5_BLEED_TIMER", f"Expected 300 s mana-bleed timer, got {lr.get('mana_pack_residual_bleed_s')}")

    # 2. Power, Death-Warp Energy Inversion, Scan Pulse, Rim Winch
    pw = fixture.get("power_and_death_warp", {})
    prime_wh = float(pw.get("prime_wake_wh", 310.0))
    spare_wake = float(pw.get("spare_wake_wh", 282.0))
    hull_debit = float(pw.get("spare_hull_debit_wh", 24.0))
    spare_net = float(pw.get("spare_net_wh", spare_wake - hull_debit))
    if abs((spare_wake - hull_debit) - spare_net) > 1e-6:
        fail("GM_DEATH_WARP_MATH", f"spare_wake ({spare_wake}) - debit ({hull_debit}) != spare_net ({spare_net})")
    if spare_net >= prime_wh:
        fail("GM_DEATH_WARP_INVERSION", f"Spare net ({spare_net} Wh) >= Prime wake ({prime_wh} Wh)")
    shorted = float(pw.get("corpse_strip_shorted_wh", 0.0))
    non_shorted = float(pw.get("corpse_strip_non_shorted_max_wh", 15.0))
    if shorted != 0.0:
        fail("GM_CORPSE_STRIP_SHORTED", f"Shorted corpse strip must be 0.0 Wh, got {shorted}")
    if non_shorted > 15.0 or (spare_net + non_shorted) >= prime_wh:
        fail("GM_CORPSE_STRIP_INVERSION", f"Non-shorted strip ({non_shorted} Wh) exceeds cap or causes inversion")
    if float(pw.get("scan_pulse_ntc_delta_c", 0.0)) != 2.0 or int(pw.get("scan_pulse_cooldown_s", 0)) != 20:
        fail("GM_SCAN_PULSE_GUARD", "Scan pulse must enforce +2.0 C NTC and 20 s cooldown")
    if float(pw.get("rim_winch_carried_kg", -1.0)) != 0.0 or not pw.get("rim_winch_persists_across_transfers", False):
        fail("GM_RIM_WINCH_GUARD", "RIM_WINCH must be 0.0 kg carried and persist across PLAYER_TRANSFERS")

    # 3. Storage baseline & Fault decoders
    sf = fixture.get("storage_and_faults", {})
    parts = (
        float(sf.get("boot_hdr_mb", 0.0))
        + float(sf.get("wdg_thermal_hist_mb", 0.0))
        + float(sf.get("wdg_bms_ripple_mb", 0.0))
        + float(sf.get("wdg_seal_trend_mb", 0.0))
    )
    baseline = float(sf.get("baseline_used_mb", 0.0))
    if abs(parts - baseline) > 1e-6:
        fail("GM_STORAGE_SUM", f"Storage baseline parts sum to {parts} MB, expected {baseline} MB")
    if sf.get("boot_hdr_tag") != "[PRE_PLAYER_T0]":
        fail("GM_EPOCH_TAG", "BOOT_HDR must carry [PRE_PLAYER_T0] epoch tag")

    rate_dry = float(sf.get("thm_85_rate_dry_basalt_c_per_min", 12.5))
    rate_shadow = float(sf.get("thm_85_rate_shadow_c_per_min", 16.0))
    cool_target = float(sf.get("thm_85_cool_target_c", 60.0))
    seen_codes = set()
    for fd in fixture.get("fault_decoders", []):
        code = fd.get("code", "")
        text = fd.get("text", "")
        seen_codes.add(code)
        if code == "THM-85":
            ntc = float(fd.get("ntc_c", 85.0))
            rate = rate_shadow if fd.get("surface") == "shadow" else rate_dry
            expected_eta = _math.ceil((ntc - cool_target) / rate * 60.0)
            if int(fd.get("eta_s", -1)) != expected_eta:
                fail("GM_THM85_ETA", f"THM-85 ETA mismatch on {fd.get('surface')}: got {fd.get('eta_s')}, expected {expected_eta}")
            if "DROP TO SHADOW" not in text:
                fail("GM_THM85_HINT", "THM-85 decoder missing DROP TO SHADOW hint")
        elif code == "PWR-SHED-1":
            if not fd.get("non_fatal", False) or "non-fatal" not in text.lower():
                fail("GM_PWR_SHED_LABEL", "PWR-SHED-1 must be clearly labeled non-fatal")
        elif code == "MEM-CRC":
            if "not storage full" not in text.lower():
                fail("GM_MEM_CRC_LABEL", "MEM-CRC decoder must include 'not storage full'")
        elif code == "COLD_SCRUB":
            if not any(tok in text for tok in ("RECOVERABLE_BY_REMEASURE", "IRREVERSIBLE")):
                fail("GM_COLD_SCRUB_TOKEN", "COLD_SCRUB stub missing recoverability token")
    for req in ("THM-85", "PWR-SHED-1", "MEM-CRC", "COLD_SCRUB"):
        if req not in seen_codes:
            fail("GM_FAULT_MISSING", f"Missing fault decoder entry for {req}")

    # 4. Persona isolation, R5 collapse, R3 backtracking/recovery
    personas = fixture.get("personas", [])
    if len(personas) != 5:
        fail("GM_PERSONA_COUNT", f"Expected 5 personas (P1..P5), got {len(personas)}")
    for p in personas:
        pid = p.get("id", "?")
        if p.get("gm_truth_leak_detected"):
            fail("GM_TRUTH_LEAK", f"{pid}: GM-truth leaked into player-visible view")
        if p.get("cross_persona_leak_detected"):
            fail("GM_CROSS_PERSONA_LEAK", f"{pid}: cross-persona leakage detected")
        if int(p.get("zero_new_info_return_turns", 0)) >= 2:
            fail("GM_R3_BACKTRACK", f"{pid}: >=2 zero-new-info return turns ({p.get('zero_new_info_return_turns')})")
        if int(p.get("recovery_turns", 0)) > 3:
            fail("GM_R3_RECOVERY", f"{pid}: >3 recovery turns ({p.get('recovery_turns')})")

    if personas:
        min_len = min(len(p.get("decision_picks", [])) for p in personas)
        consec = 0
        max_consec = 0
        for idx in range(min_len):
            counts: Dict[str, int] = {}
            for p in personas:
                pick = p["decision_picks"][idx]
                counts[pick] = counts.get(pick, 0) + 1
            if max(counts.values()) >= 4:
                consec += 1
                max_consec = max(max_consec, consec)
            else:
                consec = 0
        if max_consec >= 3:
            fail("GM_R5_COLLAPSE", f"Dominant-strategy collapse: >=4/5 identical picks for {max_consec} consecutive points")

    # 5. Cold-Resume (P6) fixture
    p6 = fixture.get("cold_resume_p6", {})
    if len(p6.get("fields", [])) < 5:
        fail("GM_P6_FIELDS", f"P6 Cold-Resume requires 5-field state sheet, got {len(p6.get('fields', []))}")
    if p6.get("surviving_log_classification") not in ("PRUNED_DIGEST_FICTION", "SPEC_BUG"):
        fail("GM_P6_CLASSIFICATION", f"Invalid P6 surviving_log_classification: {p6.get('surviving_log_classification')}")
    if p6.get("surviving_log_classification") == "SPEC_BUG":
        fail("GM_P6_PRUNED_BUG", "P6 Cold-Resume classified pruned digest as SPEC_BUG")
    if p6.get("pre_player_epoch_tag") != "[PRE_PLAYER_T0]":
        fail("GM_P6_EPOCH_TAG", "P6 Cold-Resume missing [PRE_PLAYER_T0] epoch tag")
    body_txt = p6.get("player_body_text", "").lower()
    aux_scoped = any(k in body_txt for k in ("auxiliary", "bot", "drone", "fauna", "predecessor"))
    spot_prime_hit = any(k in body_txt for k in ("spot-class", "spot scout", "spot prime"))
    if ("quadruped" in body_txt and "player" in body_txt) or (spot_prime_hit and not aux_scoped) or ("quadruped" in body_txt and not aux_scoped):
        fail("GM_P6_QUADRUPED_PLAYER", "Prime Body/player described as quadruped or Spot-class (violates ADR-002 bipedal humanoid ruling)")
    elif "quadruped" in body_txt and aux_scoped:
        warn("GM_P6_QUADRUPED_CHECK", "Quadruped keyword present alongside auxiliary/bot/drone scope; verify Prime Body stays bipedal humanoid")

    return {
        "check": "gm_kit_regression_r2",
        "validator_version": VALIDATOR_VERSION,
        "status": "PASS" if not errors else "FAIL",
        "error_count": len(errors),
        "warning_count": len(warnings),
        "errors": errors,
        "warnings": warnings,
    }



def _get_nested_path(obj: Any, dotted: str) -> Tuple[bool, Any]:
    cur = obj
    for part in dotted.split("."):
        if isinstance(cur, dict) and part in cur:
            cur = cur[part]
        elif isinstance(cur, list) and part.isdigit() and int(part) < len(cur):
            cur = cur[int(part)]
        else:
            return False, None
    return True, cur


def _set_nested_path(obj: Any, dotted: str, value: Any) -> None:
    parts = dotted.split(".")
    cur = obj
    for part in parts[:-1]:
        if isinstance(cur, dict):
            cur = cur.setdefault(part, {})
        elif isinstance(cur, list) and part.isdigit():
            cur = cur[int(part)]
    last = parts[-1]
    if isinstance(cur, dict):
        cur[last] = value
    elif isinstance(cur, list) and last.isdigit():
        cur[int(last)] = value


def _delete_nested_path(obj: Any, dotted: str) -> None:
    parts = dotted.split(".")
    cur = obj
    for part in parts[:-1]:
        if isinstance(cur, dict) and part in cur:
            cur = cur[part]
        elif isinstance(cur, list) and part.isdigit() and int(part) < len(cur):
            cur = cur[int(part)]
        else:
            return
    last = parts[-1]
    if isinstance(cur, dict) and last in cur:
        del cur[last]


def _resolve_case_path(base_dir: str, rel_or_abs: str) -> str:
    if os.path.isabs(rel_or_abs):
        return rel_or_abs
    cand = os.path.join(base_dir, rel_or_abs)
    if os.path.exists(cand):
        return cand
    return rel_or_abs


def _evaluate_slice_quick(data: Dict[str, Any], live_manifest: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    f_schema, _ = check_schema_and_provenance(data)
    f_drift, _ = check_live_lane_drift(data, live_manifest)
    f_mach, _ = check_machinations_generalized(data)
    f_pwr, _ = check_dt_rip_pwr_contracts()
    # The seam counts this evaluation reports are evidence only when the
    # HSG exploration completes: on a truncated run the backward
    # reachability map is partial, so INV-L3 counts states whose exit
    # paths were never explored. Escalate the state budget until the
    # exploration completes or the ceiling is reached; a run still
    # truncated at the ceiling keeps its HSG-TRUNCATED finding, which
    # then stands as a true incompleteness report.
    max_states = 400
    f_hsg, hsg_bots = run_hsg_and_bots(data, spare_bodies=1, seed=42, max_states=max_states)
    while hsg_bots["hsg"]["truncated"] and max_states < 25600:
        max_states *= 8
        f_hsg, hsg_bots = run_hsg_and_bots(data, spare_bodies=1, seed=42, max_states=max_states)
    all_f = f_schema + f_drift + f_mach + f_pwr + f_hsg
    p0 = sum(1 for x in all_f if x.severity == "P0")
    p1 = sum(1 for x in all_f if x.severity == "P1")
    p2 = sum(1 for x in all_f if x.severity == "P2")
    verdict = "FAIL_BLOCKED_BY_SPEC_GAPS" if p0 > 0 else ("PASS_WITH_OPEN_SEAMS" if p1 > 0 else "PASS")
    return {
        "verdict": verdict,
        "counts": {"total": len(all_f), "P0": p0, "P1": p1, "P2": p2},
        "exit_reachable": hsg_bots["hsg"]["exit_reachable"],
        "findings": [asdict(x) for x in all_f],
    }


def _resolve_case_path_with_root(base_dir: str, ref: str, fixture_root: Optional[str]) -> str:
    if fixture_root:
        cand_direct = os.path.join(fixture_root, ref)
        if os.path.exists(cand_direct):
            return cand_direct
        cand_base = os.path.join(fixture_root, os.path.basename(ref))
        if os.path.exists(cand_base):
            return cand_base
    return _resolve_case_path(base_dir, ref)


def check_regression_set(
    regression_path: str,
    current_slice_data: Optional[Dict[str, Any]] = None,
    live_manifest: Optional[Dict[str, Any]] = None,
    fixture_root: Optional[str] = None,
    skip_missing_fixtures: bool = False,
) -> Dict[str, Any]:
    """Replay an accumulated regression_cases.json list of historical misses.

    Supports schema entries with `id`, `kind`, and `assertion` / fixture probe references.
    Returns status="PASS" when all cases pass, or status="REGRESSION_FAIL" on any failure.
    """
    import copy as _copy

    with open(regression_path, "r", encoding="utf-8") as fr:
        raw = json.load(fr)

    if isinstance(raw, list):
        cases = raw
    elif isinstance(raw, dict):
        cases = raw.get("cases") if isinstance(raw.get("cases"), list) else raw.get("regression_cases", [])
    else:
        return {
            "check": "regression_set",
            "validator_version": VALIDATOR_VERSION,
            "regression_set_path": regression_path,
            "status": "REGRESSION_FAIL",
            "total_cases": 0,
            "passed": 0,
            "failed": 1,
            "cases": [{"id": "SCHEMA", "kind": "loader", "status": "FAIL", "detail": "Invalid regression_cases.json root type"}],
        }

    base_dir = os.path.dirname(os.path.abspath(regression_path))
    results: List[Dict[str, Any]] = []
    passed = 0
    failed = 0
    skipped = 0

    for idx, case in enumerate(cases, start=1):
        cid = str(case.get("id", f"CASE-{idx:03d}"))
        kind = str(case.get("kind", "gm_kit_probe")).lower()
        assertion = case.get("assertion", {}) if isinstance(case.get("assertion"), dict) else {}
        case_ok = True
        reasons: List[str] = []
        observed: Dict[str, Any] = {}

        # GOV-A06: invalidate any regression case whose explicit assertion source and target are the same artifact
        _src_raw = case.get("assertion_source") or assertion.get("source") or case.get("source")
        _tgt_raw = case.get("target") or assertion.get("target") or case.get("slice_path") or case.get("path")
        if _src_raw and _tgt_raw:
            _src_norm = str(_src_raw).strip().replace("\\", "/").lstrip("./")
            _tgt_norm = str(_tgt_raw).strip().replace("\\", "/").lstrip("./")
            if _src_norm and _src_norm == _tgt_norm:
                case_ok = False
                reasons.append(f"GOV-A06 self_referential_regression_case: source and target both resolve to {_src_norm}")
                results.append({"id": cid, "kind": kind, "status": "FAIL", "reasons": reasons, "observed": observed})
                failed += 1
                continue

        try:
            if kind in ("gm_kit_probe", "gm_kit_fixture", "gm_kit"):
                if isinstance(case.get("fixture"), dict):
                    fx = _copy.deepcopy(case["fixture"])
                else:
                    fx_ref = case.get("fixture_path") or assertion.get("fixture_path")
                    if not fx_ref:
                        raise ValueError("Missing fixture or fixture_path")
                    with open(_resolve_case_path_with_root(base_dir, str(fx_ref), fixture_root), "r", encoding="utf-8") as ff:
                        fx = json.load(ff)
                for mut in case.get("mutations", []):
                    op = mut.get("op", "set")
                    mpath = str(mut["path"])
                    if op == "delete":
                        _delete_nested_path(fx, mpath)
                    else:
                        _set_nested_path(fx, mpath, mut.get("value"))
                gk = check_gm_kit_regression(fx)
                err_codes = [e["code"] for e in gk.get("errors", [])]
                observed = {"status": gk["status"], "error_count": gk["error_count"], "error_codes": err_codes}

                exp_status = assertion.get("expected_status")
                if exp_status is not None and gk["status"] != exp_status:
                    case_ok = False
                    reasons.append(f"expected status={exp_status}, got {gk['status']}")
                exp_code = assertion.get("expected_error_code")
                if exp_code is not None and exp_code not in err_codes:
                    case_ok = False
                    reasons.append(f"expected error_code={exp_code}, got {err_codes}")
                for rc_code in assertion.get("expected_error_codes", []):
                    if rc_code not in err_codes:
                        case_ok = False
                        reasons.append(f"missing expected error_code={rc_code} in {err_codes}")
                for forb_code in assertion.get("forbidden_error_codes", []):
                    if forb_code in err_codes:
                        case_ok = False
                        reasons.append(f"unexpected forbidden error_code={forb_code}")
                if "max_errors" in assertion and gk["error_count"] > int(assertion["max_errors"]):
                    case_ok = False
                    reasons.append(f"error_count {gk['error_count']} > max_errors {assertion['max_errors']}")
                if "min_errors" in assertion and gk["error_count"] < int(assertion["min_errors"]):
                    case_ok = False
                    reasons.append(f"error_count {gk['error_count']} < min_errors {assertion['min_errors']}")

            elif kind in ("slice_assertion", "slice_probe", "slice"):
                sref = case.get("slice_path") or assertion.get("slice_path")
                if sref:
                    with open(_resolve_case_path_with_root(base_dir, str(sref), fixture_root), "r", encoding="utf-8") as fs:
                        sdata = json.load(fs)
                elif isinstance(case.get("slice_data"), dict):
                    sdata = case["slice_data"]
                elif current_slice_data is not None:
                    sdata = current_slice_data
                else:
                    raise ValueError("Missing slice_path, slice_data, or CLI slice_json")
                ev = _evaluate_slice_quick(sdata, live_manifest=live_manifest)
                cids = [f["check_id"] for f in ev["findings"]]
                observed = {"verdict": ev["verdict"], "counts": ev["counts"], "exit_reachable": ev["exit_reachable"], "check_ids": sorted(set(cids))}

                if "expected_verdict" in assertion and ev["verdict"] != assertion["expected_verdict"]:
                    case_ok = False
                    reasons.append(f"expected verdict={assertion['expected_verdict']}, got {ev['verdict']}")
                for sev, key in (("P0", "max_p0"), ("P1", "max_p1"), ("P2", "max_p2")):
                    if key in assertion and ev["counts"][sev] > int(assertion[key]):
                        case_ok = False
                        reasons.append(f"{sev}={ev['counts'][sev]} > {key}={assertion[key]}")
                for sev, key in (("P0", "exact_p0"), ("P1", "exact_p1"), ("P2", "exact_p2")):
                    if key in assertion and ev["counts"][sev] != int(assertion[key]):
                        case_ok = False
                        reasons.append(f"{sev}={ev['counts'][sev]} != {key}={assertion[key]}")
                if "exit_reachable" in assertion and bool(ev["exit_reachable"]) != bool(assertion["exit_reachable"]):
                    case_ok = False
                    reasons.append(f"exit_reachable={ev['exit_reachable']} != {assertion['exit_reachable']}")
                for mc in assertion.get("must_have_check_ids", []):
                    if mc not in cids:
                        case_ok = False
                        reasons.append(f"missing check_id={mc}")
                for nc in assertion.get("must_not_have_check_ids", []):
                    if nc in cids:
                        case_ok = False
                        reasons.append(f"forbidden check_id={nc} present")

            elif kind in ("text_guard", "forbidden_substring", "regex_guard"):
                if "text" in case:
                    txt = str(case["text"])
                else:
                    tref = case.get("path") or assertion.get("path")
                    if not tref:
                        raise ValueError("Missing text or path for text_guard")
                    with open(_resolve_case_path_with_root(base_dir, str(tref), fixture_root), "r", encoding="utf-8") as ft:
                        txt = ft.read()
                observed = {"length": len(txt)}
                for sub in assertion.get("must_contain", []):
                    if str(sub) not in txt:
                        case_ok = False
                        reasons.append(f"missing required substring: {sub!r}")
                for sub in assertion.get("must_not_contain", []):
                    if str(sub) in txt:
                        case_ok = False
                        reasons.append(f"found forbidden substring: {sub!r}")
                for pat in assertion.get("regex_must_match", []):
                    if not re.search(str(pat), txt):
                        case_ok = False
                        reasons.append(f"regex did not match: {pat!r}")
                for pat in assertion.get("regex_must_not_match", []):
                    if re.search(str(pat), txt):
                        case_ok = False
                        reasons.append(f"forbidden regex matched: {pat!r}")

            elif kind in ("json_field", "fixture_field"):
                if "data" in case:
                    jobj = case["data"]
                else:
                    jref = case.get("path") or case.get("fixture_path") or assertion.get("path")
                    if not jref:
                        raise ValueError("Missing data or path for json_field")
                    with open(_resolve_case_path_with_root(base_dir, str(jref), fixture_root), "r", encoding="utf-8") as fj:
                        jobj = json.load(fj)
                field_path = str(assertion["field"])
                exists, val = _get_nested_path(jobj, field_path)
                observed = {"field": field_path, "exists": exists, "value": val}
                if assertion.get("exists") is True and not exists:
                    case_ok = False
                    reasons.append(f"field {field_path} missing")
                if "equals" in assertion and val != assertion["equals"]:
                    case_ok = False
                    reasons.append(f"{field_path}={val!r} != {assertion['equals']!r}")
                if "not_equals" in assertion and val == assertion["not_equals"]:
                    case_ok = False
                    reasons.append(f"{field_path}={val!r} == forbidden {assertion['not_equals']!r}")
                if "gte" in assertion and (not exists or float(val) < float(assertion["gte"])):
                    case_ok = False
                    reasons.append(f"{field_path}={val!r} < {assertion['gte']}")
                if "lte" in assertion and (not exists or float(val) > float(assertion["lte"])):
                    case_ok = False
                    reasons.append(f"{field_path}={val!r} > {assertion['lte']}")
                if "in" in assertion and val not in assertion["in"]:
                    case_ok = False
                    reasons.append(f"{field_path}={val!r} not in {assertion['in']!r}")

            else:
                case_ok = False
                reasons.append(f"unsupported regression case kind: {kind}")

        except FileNotFoundError as exc:
            if skip_missing_fixtures:
                skipped += 1
                results.append({
                    "id": cid,
                    "kind": kind,
                    "status": "SKIPPED_MISSING_FIXTURE",
                    "reasons": [f"skipped missing fixture: {exc}"],
                    "observed": observed,
                })
                continue
            case_ok = False
            reasons.append(f"exception: {type(exc).__name__}: {exc}")
        except Exception as exc:
            case_ok = False
            reasons.append(f"exception: {type(exc).__name__}: {exc}")

        if case_ok:
            passed += 1
        else:
            failed += 1
        results.append({
            "id": cid,
            "kind": kind,
            "status": "PASS" if case_ok else "FAIL",
            "reasons": reasons,
            "observed": observed,
        })

    if failed > 0:
        reg_status = "REGRESSION_FAIL"
    elif passed == 0 and skipped > 0:
        reg_status = "INSUFFICIENT_FIXTURES"
    else:
        reg_status = "PASS"

    return {
        "check": "regression_set",
        "validator_version": VALIDATOR_VERSION,
        "regression_set_path": regression_path,
        "fixture_root": fixture_root,
        "skip_missing_fixtures": skip_missing_fixtures,
        "status": reg_status,
        "total_cases": len(cases),
        "passed": passed,
        "failed": failed,
        "skipped": skipped,
        "cases": results,
    }


def _extract_round_metrics(entry: Dict[str, Any], idx: int) -> Dict[str, Any]:
    """Normalize a single ledger JSONL entry into slice P0/P1 counts and hashes."""
    round_label = str(entry.get("round") or entry.get("round_id") or entry.get("run_id") or f"round_{idx}")
    slices_raw = entry.get("slices")
    per_slice: Dict[str, Dict[str, Any]] = {}
    total_p0 = 0
    total_p1 = 0
    hashes: Dict[str, str] = {}

    if isinstance(slices_raw, dict) and slices_raw:
        for sname in sorted(slices_raw.keys()):
            sval = slices_raw[sname]
            if not isinstance(sval, dict):
                continue
            counts = sval.get("counts", sval)
            p0 = int(counts.get("P0", counts.get("p0", 0)))
            p1 = int(counts.get("P1", counts.get("p1", 0)))
            sh = str(
                sval.get("output_sha256")
                or sval.get("slice_sha256")
                or sval.get("sha256")
                or sval.get("hash")
                or sval.get("coop_end_hash")
                or ""
            )
            key = sname
            m = re.match(r"^(slice_0[1-6])", sname)
            if m:
                key = m.group(1)
            per_slice[key] = {"P0": p0, "P1": p1, "sha256": sh}
            total_p0 += p0
            total_p1 += p1
            hashes[key] = sh
    else:
        counts = entry.get("counts", entry)
        total_p0 = int(counts.get("total_p0", counts.get("P0", counts.get("p0", 0))))
        total_p1 = int(counts.get("total_p1", counts.get("P1", counts.get("p1", 0))))
        raw_hashes = entry.get("slice_hashes") or entry.get("hashes") or {}
        if isinstance(raw_hashes, dict):
            for k, v in sorted(raw_hashes.items()):
                m = re.match(r"^(slice_0[1-6])", str(k))
                norm_k = m.group(1) if m else str(k)
                hashes[norm_k] = str(v)

    return {
        "round": round_label,
        "total_p0": total_p0,
        "total_p1": total_p1,
        "total_p0_p1": total_p0 + total_p1,
        "hashes": hashes,
        "slices": per_slice,
    }


def check_plateau(ledger_jsonl_path: str, plateau_rounds: int = 3) -> Dict[str, Any]:
    """Read prior round ledger JSONL and detect plateau over the last N consecutive rounds.

    Emits status="PLATEAU_ACTIVE" when N consecutive rounds show zero net P0/P1 reduction
    and identical/unchanged slice hashes across slice_01..06.
    """
    n = max(2, int(plateau_rounds))
    entries: List[Dict[str, Any]] = []
    with open(ledger_jsonl_path, "r", encoding="utf-8") as fl:
        for line in fl:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            entries.append(json.loads(s))

    if len(entries) < n:
        return {
            "check": "plateau_check",
            "validator_version": VALIDATOR_VERSION,
            "ledger_path": ledger_jsonl_path,
            "plateau_rounds_required": n,
            "rounds_observed": len(entries),
            "plateau_active": False,
            "status": "INSUFFICIENT_HISTORY",
            "window": [_extract_round_metrics(e, i + 1) for i, e in enumerate(entries)],
        }

    window_raw = entries[-n:]
    window = [_extract_round_metrics(e, len(entries) - n + i + 1) for i, e in enumerate(window_raw)]

    first = window[0]
    last = window[-1]
    net_p0_delta = last["total_p0"] - first["total_p0"]
    net_p1_delta = last["total_p1"] - first["total_p1"]
    net_total_delta = last["total_p0_p1"] - first["total_p0_p1"]

    step_deltas = [
        window[i]["total_p0_p1"] - window[i - 1]["total_p0_p1"]
        for i in range(1, len(window))
    ]
    zero_net_reduction = (net_total_delta >= 0) and all(d >= 0 for d in step_deltas)

    # Compare slice hashes strictly across all N rounds in the window
    hash_dicts = [w["hashes"] for w in window]
    hashes_identical = bool(hash_dicts[0]) and all(hd == hash_dicts[0] for hd in hash_dicts[1:])

    changed_slices: List[str] = []
    if not hashes_identical:
        all_keys = sorted(set().union(*(hd.keys() for hd in hash_dicts)))
        for k in all_keys:
            vals = [hd.get(k, "") for hd in hash_dicts]
            if len(set(vals)) > 1:
                changed_slices.append(k)

    plateau_active = zero_net_reduction and hashes_identical
    return {
        "check": "plateau_check",
        "validator_version": VALIDATOR_VERSION,
        "ledger_path": ledger_jsonl_path,
        "plateau_rounds_required": n,
        "rounds_observed": len(entries),
        "plateau_active": plateau_active,
        "status": "PLATEAU_ACTIVE" if plateau_active else "PROGRESSING",
        "net_p0_delta": net_p0_delta,
        "net_p1_delta": net_p1_delta,
        "net_p0_p1_delta": net_total_delta,
        "step_p0_p1_deltas": step_deltas,
        "hashes_identical": hashes_identical,
        "changed_slices": changed_slices,
        "window": [
            {
                "round": w["round"],
                "total_p0": w["total_p0"],
                "total_p1": w["total_p1"],
                "total_p0_p1": w["total_p0_p1"],
                "hash_digest": hashlib.sha256(
                    json.dumps(w["hashes"], sort_keys=True, separators=(",", ":")).encode("utf-8")
                ).hexdigest()[:16],
            }
            for w in window
        ],
    }


def check_research_block(md_path: str) -> Dict[str, Any]:
    """Verify a Markdown run report contains a generic research-ideas section."""
    if not os.path.exists(md_path):
        return {
            "check": "research_block",
            "validator_version": VALIDATOR_VERSION,
            "path": md_path,
            "status": "FAIL",
            "errors": [f"File not found: {md_path}"],
        }
    with open(md_path, "r", encoding="utf-8", errors="replace") as rf:
        text = rf.read()
    lower = text.lower()
    has_heading = any(
        h in lower
        for h in [
            "research ideas",
            "external + internal research",
            "research and design ideas",
            "seed core patterns",
        ]
    )
    bullet_lines = [ln.strip() for ln in text.splitlines() if ln.strip().startswith(("- ", "* ")) or (len(ln.strip()) > 2 and ln.strip()[0].isdigit() and ". " in ln.strip()[:4])]
    has_proposal = ("PROP-" in text) or ("cross-lane" in lower) or ("seed" in lower)
    errors = []
    if not has_heading:
        errors.append("Missing research-ideas section heading.")
    if len(bullet_lines) < 2:
        errors.append(f"Expected >= 2 structured idea/finding lines, found {len(bullet_lines)}.")
    if not has_proposal:
        errors.append("Missing proposal or cross-lane/seed provenance reference.")
    return {
        "check": "research_block",
        "validator_version": VALIDATOR_VERSION,
        "path": md_path,
        "status": "PASS" if not errors else "FAIL",
        "has_heading": has_heading,
        "structured_lines": len(bullet_lines),
        "has_proposal_or_provenance": has_proposal,
        "errors": errors,
    }


def check_exit_reachability_dir(slices_dir: str, spare_bodies: int = 1, seed: int = 42, override_start_wh: Optional[float] = None) -> Dict[str, Any]:
    """Standing per-slice exit-reachability round gate (T2-SLICE-01 / GOV-A12)."""
    if not os.path.isdir(slices_dir):
        return {
            "check": "exit_reachability_dir",
            "slices_dir": slices_dir,
            "spare_bodies_alive": spare_bodies,
            "status": "FAIL",
            "error": f"slices directory not found: {slices_dir}",
            "total_slices": 0,
            "reachable_count": 0,
            "unreachable_slices": [],
            "slices": [],
        }
    slice_files = sorted(f for f in os.listdir(slices_dir) if f.endswith(".json"))
    results: List[Dict[str, Any]] = []
    unreachable: List[str] = []
    for fname in slice_files:
        fpath = os.path.join(slices_dir, fname)
        with open(fpath, "r", encoding="utf-8") as fs:
            sdata = json.load(fs)
        _, hsg_bots = run_hsg_and_bots(sdata, spare_bodies=spare_bodies, seed=seed, override_start_wh=override_start_wh)
        er = bool(hsg_bots["hsg"]["exit_reachable"])
        if not er:
            unreachable.append(fname)
        results.append({
            "slice_file": fname,
            "slice_id": sdata.get("meta", {}).get("slice_id", fname),
            "exit_reachable": er,
            "states_explored": hsg_bots["hsg"]["states_explored"],
            "dead_end_nodes": hsg_bots["hsg"]["dead_end_nodes"],
        })
    ok = len(slice_files) > 0 and len(unreachable) == 0
    return {
        "check": "exit_reachability_dir",
        "slices_dir": slices_dir,
        "spare_bodies_alive": spare_bodies,
        "status": "PASS" if ok else "FAIL",
        "total_slices": len(slice_files),
        "reachable_count": len(slice_files) - len(unreachable),
        "unreachable_slices": unreachable,
        "slices": results,
    }


def check_botw_mushoku_invariants(root: Any = None) -> Dict[str, Any]:
    """Validate BOTW physics/chemistry numeric bounds and Mushoku travel/fork & raid caps (GAP-BOTW-13)."""
    base = str(root) if root is not None else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    errors: List[str] = []
    checks: Dict[str, bool] = {}

    # 1. Load SSOT module from target root
    ssot_path = os.path.join(base, "sim", "dormant_thread_ssot.py")
    if not os.path.isfile(ssot_path):
        errors.append(f"missing SSOT module: {ssot_path}")
        return {"check": "botw_mushoku_invariants", "status": "FAIL", "checks": checks, "errors": errors}

    spec = importlib.util.spec_from_file_location("dt_ssot_b6", ssot_path)
    if spec is None or spec.loader is None:
        errors.append("failed to create module spec for sim/dormant_thread_ssot.py")
        return {"check": "botw_mushoku_invariants", "status": "FAIL", "checks": checks, "errors": errors}
    ssot = importlib.util.module_from_spec(spec)
    sys.modules["dt_ssot_b6"] = ssot
    spec.loader.exec_module(ssot)

    # 2. BOTW physics/chemistry numeric bounds on SSOT
    pts = ssot.PowerThermalSpec()
    b_cap_ok = pts.battery_capacity_wh > 0 and 0.0 <= pts.battery_start_wh <= pts.battery_capacity_wh
    checks["botw_battery_bounds"] = b_cap_ok
    if not b_cap_ok:
        errors.append(f"battery bounds invalid: start={pts.battery_start_wh}, cap={pts.battery_capacity_wh}")

    solar_ok = pts.damaged_solar_peak_w >= pts.day0_throttled_compute_ceiling_w > 0
    checks["botw_solar_vs_compute_bounds"] = solar_ok
    if not solar_ok:
        errors.append(f"solar/compute bounds invalid: solar={pts.damaged_solar_peak_w}, ceiling={pts.day0_throttled_compute_ceiling_w}")

    avionics_ok = 0.0 < pts.p_avionics_min_w <= pts.p_avionics_nominal_w <= pts.p_avionics_max_w
    checks["botw_avionics_bounds"] = avionics_ok
    if not avionics_ok:
        errors.append("avionics power bounds out of order")

    transport_ok = 0.0 < pts.transport_wh_per_km_unshielded <= pts.transport_wh_per_km_shielded
    checks["botw_transport_bounds"] = transport_ok
    if not transport_ok:
        errors.append("transport Wh/km bounds out of order")

    z7b_ok = 0.0 < pts.zone_7b_entry_floor_wh < pts.battery_capacity_wh
    checks["botw_zone_7b_floor_bounds"] = z7b_ok
    if not z7b_ok:
        errors.append(f"zone_7b_entry_floor_wh out of range: {pts.zone_7b_entry_floor_wh}")

    xl1 = ssot.XL_S4_01_SPEC
    xl1_ok = (
        0 <= xl1.domain_min_bps <= xl1.passive_cool_bps <= xl1.nominal_e4_bps <= xl1.hardcore_e4_bps <= xl1.domain_max_bps
        and 0 < xl1.shunt_throttle_at_bps <= 10000
        and xl1.shunt_throttle_net_bps < 0
    )
    checks["botw_xl_s4_01_bounds"] = xl1_ok
    if not xl1_ok:
        errors.append(f"XL_S4_01_SPEC bounds invalid: {xl1}")

    xl2 = ssot.XL_S4_02_BOUNDS
    xl2_ok = (
        0 <= xl2.min_ops_per_tick <= xl2.default_ops_per_tick <= xl2.sustained_cap_ops_per_tick <= xl2.burst_max_ops_per_tick
        and 0.0 < xl2.thermal_stepdown_temp_c <= 85.0
        and 0.0 < xl2.shed_tier3_soc_pct < 100.0
    )
    checks["botw_xl_s4_02_bounds"] = xl2_ok
    if not xl2_ok:
        errors.append(f"XL_S4_02_BOUNDS invalid: {xl2}")

    # Optional weather stacking cap check in LANE-B when present
    lane_b_path = os.path.join(base, "docs", "lanes", "LANE-B-RUNE-MAGIC-SPEC.md")
    if os.path.isfile(lane_b_path):
        lane_b_txt = open(lane_b_path, "r", encoding="utf-8", errors="ignore").read()
        m_mult = re.search(r"total\\?_mult\s*\\?=\s*min\(\s*([0-9]+(?:\.[0-9]+)?)", lane_b_txt)
        if m_mult:
            cap = float(m_mult.group(1))
            mult_ok = 1.0 <= cap <= 3.0
            checks["botw_weather_stack_cap"] = mult_ok
            if not mult_ok:
                errors.append(f"LANE-B weather stacking cap out of [1.0, 3.0]: {cap}")

    # 3. Mushoku travel/fork offset and raid cap check in LANE-K
    lane_k_path = os.path.join(base, "docs", "lanes", "LANE-K-NARRATIVE-BRANCHES-ENDINGS.md")
    if not os.path.isfile(lane_k_path):
        errors.append(f"missing LANE-K: {lane_k_path}")
        checks["mushoku_lane_k_present"] = False
    else:
        lk_txt = open(lane_k_path, "r", encoding="utf-8", errors="ignore").read()
        m_fork_a = re.search(r"Fork A offset\s+t_depart_macro\s*-\s*(\d+)", lk_txt)
        fork_a_ok = bool(m_fork_a) and int(m_fork_a.group(1)) == 24
        checks["mushoku_fork_a_offset"] = fork_a_ok
        if not fork_a_ok:
            errors.append("Mushoku Fork A offset missing or not equal to t_depart_macro - 24")

        m_fork_b = re.search(r"Fork B max raid cap\s+(\d+)", lk_txt)
        fork_b_ok = bool(m_fork_b) and 0 < int(m_fork_b.group(1)) <= 24
        checks["mushoku_fork_b_raid_cap"] = fork_b_ok
        if not fork_b_ok:
            errors.append("Mushoku Fork B max raid cap missing or exceeds 24")

        m_roster = re.search(r"max\s+(\d+)\s+entities:\s*(\d+)x(\d+)\s+or\s+(\d+)x(\d+)", lk_txt)
        if m_roster:
            cap_e = int(m_roster.group(1))
            prod1 = int(m_roster.group(2)) * int(m_roster.group(3))
            prod2 = int(m_roster.group(4)) * int(m_roster.group(5))
            roster_ok = cap_e == 24 and prod1 == cap_e and prod2 == cap_e
        else:
            roster_ok = False
        checks["mushoku_raid_roster_math"] = roster_ok
        if not roster_ok:
            errors.append("Mushoku Multi-Party Raid roster math invalid (expected max 24 entities: 4x6 or 3x8)")

        m_fork_e = re.search(r"Fork E\s+Mushoku Tensei tagged\s+inspiration_only", lk_txt)
        fork_e_ok = bool(m_fork_e)
        checks["mushoku_inspiration_only_tag"] = fork_e_ok
        if not fork_e_ok:
            errors.append("Mushoku Fork E inspiration_only provenance tag missing")

    return {
        "check": "botw_mushoku_invariants",
        "status": "PASS" if not errors else "FAIL",
        "checks": checks,
        "errors": errors,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Dormant Thread Pre-Code Spec-Validation Harness v3")
    parser.add_argument("slice_json", nargs="?", default=None, help="Path to declarative slice JSON file")
    parser.add_argument("--gm-kit-check", default=None, help="Path to Round 2 GM-Kit regression fixture JSON")
    parser.add_argument("--regression-set", default=None, help="Path to accumulated regression_cases.json list of historical misses")
    parser.add_argument("--fixture-root", default=None, help="Optional root directory for resolving relative regression fixture paths")
    parser.add_argument("--skip-missing-fixtures", action="store_true", help="Skip regression cases whose external fixture files are not staged")
    parser.add_argument("--plateau-check", default=None, help="Path to prior round ledger JSONL for plateau detection")
    parser.add_argument("--plateau-rounds", type=int, default=3, help="Number of consecutive rounds for plateau check (default 3)")
    parser.add_argument("--check-research-block", default=None, help="Path to Markdown run report to verify generic research-ideas section")
    parser.add_argument("--check-exit-reachability-dir", default=None, help="Directory of slice JSON files to run standing per-slice exit-reachability gate (T2-SLICE-01)")
    parser.add_argument("--graph-json", default=None, help="Path to graph/storyline.json for B-7 invariant checks")
    parser.add_argument("--check-b7-invariants", action="store_true", help="Run check_sequence_independence, check_ending_band_disjointness, and check_tech_tree_graph")
    parser.add_argument("--live-lanes-json", help="Optional live lanes manifest JSON")
    parser.add_argument("--report-md", help="Optional Markdown report output path")
    parser.add_argument("--report-json", help="Optional JSON report output path")
    parser.add_argument("--seed", type=int, default=42, help="Deterministic PRNG seed")
    parser.add_argument("--spare-bodies", type=int, default=1, choices=[0, 1, 2, 3], help="spare_bodies_alive mode (default 1 standard, 0 hardcore)")
    parser.add_argument("--start-wh", type=float, default=None, help="Optional start Wh override")
    parser.add_argument("--events-jsonl", help="Optional path to write append-only events.jsonl for cooperative trace")
    parser.add_argument("--replay-log", help="Optional path to existing events.jsonl to replay & verify SHA-256")
    parser.add_argument("--ascii", action="store_true", help="Print fixed-width 7-bit ASCII map")
    parser.add_argument("--ascii-schema", default=None, help="Path to ascii_map_schema.json")
    parser.add_argument("--ssot-path", default=None, help="Path to dormant_thread_ssot.py for SSOT-PARITY-01 dynamic check")
    parser.add_argument("--strict-gates", action="store_true", help="Promote BAT-GUARD-01, SSOT-PARITY-01, and SCHEMA-PRE-01 to failing exit code 1")
    parser.add_argument("--ascii-mode", default="both", choices=["zone", "site", "both"], help="ASCII map view mode")
    args = parser.parse_args()

    if (args.gm_kit_check or args.regression_set or args.plateau_check or args.check_research_block or args.check_exit_reachability_dir or args.check_b7_invariants) and not args.slice_json:
        standalone_out: Dict[str, Any] = {}
        exit_rc = 0
        live_manifest_sa = None
        if args.live_lanes_json:
            with open(args.live_lanes_json, "r", encoding="utf-8") as fm:
                live_manifest_sa = json.load(fm)
        if args.gm_kit_check:
            with open(args.gm_kit_check, "r", encoding="utf-8") as fg:
                gk_res = check_gm_kit_regression(json.load(fg))
            standalone_out["gm_kit_check"] = gk_res
            if gk_res["status"] != "PASS":
                exit_rc = 1
        if args.regression_set:
            reg_res = check_regression_set(
                args.regression_set,
                live_manifest=live_manifest_sa,
                fixture_root=args.fixture_root,
                skip_missing_fixtures=args.skip_missing_fixtures,
            )
            standalone_out["regression_set"] = reg_res
            if reg_res["status"] != "PASS":
                exit_rc = 1
        if args.plateau_check:
            pl_res = check_plateau(args.plateau_check, plateau_rounds=args.plateau_rounds)
            standalone_out["plateau_check"] = pl_res
        if args.check_research_block:
            rb_res = check_research_block(args.check_research_block)
            standalone_out["research_block"] = rb_res
            if rb_res["status"] != "PASS":
                exit_rc = 1
        if args.check_exit_reachability_dir:
            er_res = check_exit_reachability_dir(args.check_exit_reachability_dir, spare_bodies=args.spare_bodies, seed=args.seed, override_start_wh=args.start_wh)
            standalone_out["exit_reachability_dir"] = er_res
            if er_res["status"] != "PASS":
                exit_rc = 1
        if args.check_b7_invariants:
            repo_root_sa = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            g_path_sa = args.graph_json or os.path.join(repo_root_sa, "graph", "storyline.json")
            s6_path_sa = os.path.join(repo_root_sa, "data", "slices", "slice_06_act3_endings_matrix_r20.json")
            with open(g_path_sa, "r", encoding="utf-8") as fg_sa:
                g_data_sa = json.load(fg_sa)
            with open(s6_path_sa, "r", encoding="utf-8") as fs6_sa:
                s6_data_sa = json.load(fs6_sa)
            seq_res = check_sequence_independence(g_data_sa)
            band_res = check_ending_band_disjointness(g_data_sa, s6_data_sa)
            tt_res = check_tech_tree_graph(g_data_sa)
            b7_ok = seq_res["ok"] and band_res["ok"] and tt_res["ok"]
            standalone_out["b7_invariants"] = {
                "status": "PASS" if b7_ok else "FAIL",
                "sequence_independence": seq_res,
                "ending_band_disjointness": band_res,
                "tech_tree_graph": tt_res,
            }
            if not b7_ok:
                exit_rc = 1
        # Preserve exact single-key output shape for standalone --gm-kit-check compatibility
        if len(standalone_out) == 1:
            print(json.dumps(next(iter(standalone_out.values())), indent=2))
        else:
            print(json.dumps(standalone_out, indent=2))
        raise SystemExit(exit_rc)
    if not args.slice_json:
        parser.error("slice_json is required unless --gm-kit-check, --regression-set, or --plateau-check is specified standalone")

    with open(args.slice_json, "rb") as fb:
        raw_bytes = fb.read()
    slice_sha256 = hashlib.sha256(raw_bytes).hexdigest()
    data = json.loads(raw_bytes.decode("utf-8"))

    if args.replay_log:
        rep = replay_events_file(data, args.replay_log, spare_bodies=args.spare_bodies, override_start_wh=args.start_wh)
        print(json.dumps(rep, indent=2))
        return

    live_manifest = None
    if args.live_lanes_json:
        with open(args.live_lanes_json, "r", encoding="utf-8") as fm:
            live_manifest = json.load(fm)

    f_schema, schema_stats = check_schema_and_provenance(data)
    f_drift, drift_stats = check_live_lane_drift(data, live_manifest)
    f_mach, mach_stats = check_machinations_generalized(data)
    f_pwr, pwr_stats = check_dt_rip_pwr_contracts()
    f_hsg, hsg_bots = run_hsg_and_bots(data, spare_bodies=args.spare_bodies, seed=args.seed, override_start_wh=args.start_wh)
    gf_hooks = check_greenfield_hooks(data)

    f_bat, bat_unguarded = check_unguarded_wh_verbs(data)
    f_ssot, ssot_stats = check_ssot_parity(data, args.ssot_path)
    b7_invariants_res = None
    f_b7: list[Finding] = []
    repo_root_live = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    g_path_live = args.graph_json or os.path.join(repo_root_live, "graph", "storyline.json")
    if (args.check_b7_invariants or os.path.exists(g_path_live)) and os.path.exists(g_path_live):
        with open(g_path_live, "r", encoding="utf-8") as fg_live:
            g_data_live = json.load(fg_live)
        seq_live = check_sequence_independence(g_data_live)
        tt_live = check_tech_tree_graph(g_data_live)
        if "post_ending_contract" in data and "teaching_balance_bands" in data.get("post_ending_contract", {}):
            band_live = check_ending_band_disjointness(g_data_live, data)
        else:
            s6_live_path = os.path.join(repo_root_live, "data", "slices", "slice_06_act3_endings_matrix_r20.json")
            if os.path.exists(s6_live_path):
                with open(s6_live_path, "r", encoding="utf-8") as fs6_live:
                    band_live = check_ending_band_disjointness(g_data_live, json.load(fs6_live))
            else:
                band_live = {"ok": True, "points_checked": 0, "overlaps": [], "gaps": [], "edge_mismatches": [], "errors": []}
        b7_invariants_res = {
            "status": "PASS" if (seq_live["ok"] and band_live["ok"] and tt_live["ok"]) else "FAIL",
            "sequence_independence": seq_live,
            "ending_band_disjointness": band_live,
            "tech_tree_graph": tt_live,
        }
        if not seq_live["ok"]:
            f_b7.append(Finding(severity="P0", check_id="B7-SEQ-INDEP-01", location="graph/storyline.json", message="; ".join(seq_live["errors"])))
        if not band_live["ok"]:
            f_b7.append(Finding(severity="P0", check_id="B7-ENDING-BAND-01", location="slice_06", message="; ".join(band_live["errors"])))
        if not tt_live["ok"]:
            f_b7.append(Finding(severity="P0", check_id="B7-TECH-TREE-01", location="graph/storyline.json", message="; ".join(tt_live["errors"])))
    all_findings = f_schema + f_drift + f_mach + f_pwr + f_hsg + f_bat + f_ssot + f_b7
    p0 = sum(1 for x in all_findings if x.severity == "P0")
    p1 = sum(1 for x in all_findings if x.severity == "P1")
    p2 = sum(1 for x in all_findings if x.severity == "P2")
    verdict = "FAIL_BLOCKED_BY_SPEC_GAPS" if p0 > 0 else ("PASS_WITH_OPEN_SEAMS" if p1 > 0 else "PASS")

    replay_info = None
    if args.events_jsonl and hsg_bots["bots"]["cooperative"]["trace"]:
        replay_info = write_events_and_replay(
            data, hsg_bots["bots"]["cooperative"]["trace"],
            spare_bodies=args.spare_bodies, seed=args.seed,
            events_path=args.events_jsonl, override_start_wh=args.start_wh,
        )

    result = {
        "validator_version": VALIDATOR_VERSION,
        "schema_version": SCHEMA_VERSION,
        "slice_id": data["meta"]["slice_id"],
        "slice_file": os.path.basename(args.slice_json),
        "slice_sha256": slice_sha256,
        "verdict": verdict,
        "counts": {"total": len(all_findings), "P0": p0, "P1": p1, "P2": p2},
        "schema_stats": schema_stats,
        "drift": drift_stats,
        "machinations": mach_stats,
        "power_contracts": pwr_stats,
        "hsg": hsg_bots["hsg"],
        "bots": hsg_bots["bots"],
        "greenfield_hooks": gf_hooks,
        "ssot_parity": ssot_stats,
        "bat_guard_unguarded": bat_unguarded,
        "replay_check": replay_info,
        "gm_kit_check": (check_gm_kit_regression(json.load(open(args.gm_kit_check, "r", encoding="utf-8"))) if args.gm_kit_check else None),
        "regression_set": (check_regression_set(args.regression_set, current_slice_data=data, live_manifest=live_manifest) if args.regression_set else None),
        "plateau_check": (check_plateau(args.plateau_check, plateau_rounds=args.plateau_rounds) if args.plateau_check else None),
        "b7_invariants": b7_invariants_res,
        "findings": [asdict(x) for x in all_findings],
    }

    if args.report_json:
        with open(args.report_json, "w", encoding="utf-8") as fj:
            json.dump(result, fj, indent=2)
    if args.report_md:
        with open(args.report_md, "w", encoding="utf-8") as fm:
            fm.write(render_markdown_report(result))

    if args.ascii:
        schema_path = args.ascii_schema or os.path.join(os.path.dirname(os.path.abspath(__file__)), "ascii_map_schema.json")
        if os.path.exists(schema_path):
            with open(schema_path, "r", encoding="utf-8") as fa:
                mschema = json.load(fa)
            init_st = build_initial_fixed_state(data, spare_bodies=args.spare_bodies, override_start_wh=args.start_wh)
            if args.ascii_mode in ("zone", "both"):
                print(render_ascii_zone_map(data, mschema, init_st["current_node"]))
            if args.ascii_mode in ("site", "both"):
                print(render_ascii_site_map(data, mschema, init_st["current_node"], init_st))

    summary = {
        "slice_id": result["slice_id"],
        "spare_bodies_alive": args.spare_bodies,
        "verdict": verdict,
        "counts": result["counts"],
        "start_node": result["hsg"]["start_node"],
        "exit_reachable": result["hsg"]["exit_reachable"],
        "dead_end_nodes": result["hsg"]["dead_end_nodes"],
        "deficit_slots": result["machinations"]["deficit_slots"],
        "drift_status": result["drift"]["drift_status"],
        "initial_hash": result["hsg"]["initial_state_hash_sha256"][:16],
        "coop_end_hash": result["hsg"]["cooperative_end_hash_sha256"][:16],
        "replay_ok": replay_info["ok"] if replay_info else None,
        "replay_events": replay_info["events_replayed"] if replay_info else 0,
    }
    if result["regression_set"] is not None:
        summary["regression_status"] = result["regression_set"]["status"]
        summary["regression_passed"] = result["regression_set"]["passed"]
        summary["regression_failed"] = result["regression_set"]["failed"]
    if result["plateau_check"] is not None:
        summary["plateau_status"] = result["plateau_check"]["status"]
        summary["plateau_active"] = result["plateau_check"]["plateau_active"]
    summary["hardcore_permadeath"] = bool(args.spare_bodies == 0 and not result["hsg"]["exit_reachable"])
    summary["strict_gates"] = bool(args.strict_gates)
    summary["strict_gates_triggered"] = sorted({x.check_id for x in all_findings if x.check_id in {"BAT-GUARD-01", "SSOT-PARITY-01", "SCHEMA-PRE-01"}})
    print(json.dumps(summary, indent=2))
    strict_gate_ids = {"BAT-GUARD-01", "SSOT-PARITY-01", "SCHEMA-PRE-01"}
    strict_hits = sorted({x.check_id for x in all_findings if x.check_id in strict_gate_ids})
    if args.strict_gates and (strict_hits or verdict == "FAIL_BLOCKED_BY_SPEC_GAPS"):
        raise SystemExit(1)
    if result["regression_set"] is not None and result["regression_set"]["status"] != "PASS":
        raise SystemExit(1)


def check_sequence_independence(graph_data: dict[str, Any]) -> dict[str, Any]:
    """GAP-BOTW-09: Stateful evaluator for 4! = 24 clue-pair permutation commutativity and Act 1 callback guard."""
    import itertools
    import re

    errors: list[str] = []
    clue_graph = graph_data.get("clue_graph")
    invariants = graph_data.get("sequence_independence_invariants")

    if not isinstance(clue_graph, dict):
        return {
            "ok": False,
            "permutations_checked": 0,
            "inv_seq_clue_01": False,
            "inv_seq_mem_01": False,
            "errors": ["Missing clue_graph in graph_data"],
        }
    if not isinstance(invariants, dict):
        return {
            "ok": False,
            "permutations_checked": 0,
            "inv_seq_clue_01": False,
            "inv_seq_mem_01": False,
            "errors": ["Missing sequence_independence_invariants in graph_data"],
        }

    inv_clue = invariants.get("INV-SEQ-CLUE-01")
    inv_mem = invariants.get("INV-SEQ-MEM-01")
    inv_clue_ok = isinstance(inv_clue, dict) and bool(inv_clue.get("commutes_over_permutations"))
    inv_mem_ok = isinstance(inv_mem, dict) and bool(inv_mem.get("blocks_when_false"))

    if not inv_clue_ok:
        errors.append("INV-SEQ-CLUE-01 missing or commutes_over_permutations is not true")
    if not inv_mem_ok:
        errors.append("INV-SEQ-MEM-01 missing or blocks_when_false is not true")

    # 1. Verify parity between INV-SEQ-CLUE-01 fields and clue_graph
    cg_exit_threshold = clue_graph.get("exit_threshold_pairs")
    cg_full_bonus = clue_graph.get("full_bonus_pairs")
    cg_bonus_channel = clue_graph.get("epistemic_bonus_channel")

    if cg_bonus_channel != "DIRECT_SENSOR":
        errors.append(f"Expected epistemic_bonus_channel DIRECT_SENSOR, got {cg_bonus_channel!r}")

    if isinstance(inv_clue, dict):
        inv_exit = inv_clue.get("exit_threshold_pairs")
        inv_bonus = inv_clue.get("full_bonus_pairs")
        inv_chan = inv_clue.get("bonus_channel")
        if inv_exit != cg_exit_threshold:
            errors.append(f"INV-SEQ-CLUE-01 exit_threshold_pairs ({inv_exit!r}) != clue_graph ({cg_exit_threshold!r})")
        if inv_bonus != cg_full_bonus:
            errors.append(f"INV-SEQ-CLUE-01 full_bonus_pairs ({inv_bonus!r}) != clue_graph ({cg_full_bonus!r})")
        if inv_chan != cg_bonus_channel:
            errors.append(f"INV-SEQ-CLUE-01 bonus_channel ({inv_chan!r}) != clue_graph ({cg_bonus_channel!r})")

    clue_pairs = clue_graph.get("clue_pairs", [])
    if len(clue_pairs) != 4:
        errors.append(f"Expected 4 clue pairs for 4!=24 permutation check, found {len(clue_pairs)}")
        return {
            "ok": False,
            "permutations_checked": 0,
            "inv_seq_clue_01": inv_clue_ok,
            "inv_seq_mem_01": inv_mem_ok,
            "errors": errors,
        }

    # 2. Check no clue pair carries order-dependent constraints (requires_prior / order_dependent: true)
    flag_map: dict[str, str] = {}
    reader_gate_map: dict[str, str] = {}
    for cp in clue_pairs:
        cid = str(cp.get("clue_pair_id", ""))
        fname = str(cp.get("flag_name", ""))
        rgate = str(cp.get("reader_gate_node", "N-A1-08"))
        flag_map[cid] = fname
        reader_gate_map[cid] = rgate
        if cp.get("requires_prior"):
            errors.append(f"Clue pair {cid} has order-dependent requires_prior: {cp.get('requires_prior')!r}")
        if cp.get("order_dependent") is True:
            errors.append(f"Clue pair {cid} declares order_dependent: true")

    if len(set(flag_map.values())) != 4 or any(not v for v in flag_map.values()):
        errors.append("Each clue pair must map to a unique non-empty flag_name")

    # 3. Verify live node wiring: every clue pair flag is written by >=1 live node and read by N-A1-08 (or reader_gate_node)
    def _split_flags(raw: Any) -> set[str]:
        return {tok for tok in re.split(r"[,\s]+", str(raw or "")) if tok}

    nodes = graph_data.get("nodes", [])
    node_by_id = {n.get("id"): n for n in nodes if isinstance(n, dict) and n.get("id")}
    all_writers: dict[str, set[str]] = {}
    for nid, node in node_by_id.items():
        for wf in _split_flags(node.get("Writes_Flags")):
            all_writers.setdefault(wf, set()).add(nid)

    for cid, fname in flag_map.items():
        writers = all_writers.get(fname, set())
        if not writers:
            errors.append(f"Clue pair flag {fname} ({cid}) is not written by any live node's Writes_Flags")
        gate_id = reader_gate_map.get(cid, "N-A1-08")
        gate_node = node_by_id.get(gate_id)
        if gate_node is None:
            errors.append(f"Exit gate node {gate_id} for {cid} missing from graph nodes")
        else:
            gate_reads = _split_flags(gate_node.get("Reads_Flags"))
            if fname not in gate_reads:
                errors.append(f"Clue pair flag {fname} ({cid}) is not read by exit gate node {gate_id} Reads_Flags")

    # 4. Stateful transition trace across all 4! = 24 permutations
    exit_threshold = int(cg_exit_threshold) if isinstance(cg_exit_threshold, int) else 2
    full_bonus = int(cg_full_bonus) if isinstance(cg_full_bonus, int) else 4
    cp_by_id = {cp.get("clue_pair_id"): cp for cp in clue_pairs}

    def _run_stateful_trace(order: tuple[str, ...]) -> tuple[tuple[tuple[str, bool], ...], bool, int | None, bool, list[str]]:
        trace_errors: list[str] = []
        state: dict[str, bool] = {fname: False for fname in flag_map.values()}
        exit_triggered = False
        exit_step: int | None = None
        bonus_triggered = False
        for step_idx, cid in enumerate(order, start=1):
            cp = cp_by_id[cid]
            fname = flag_map[cid]
            req = cp.get("requires_prior")
            if req:
                req_list = [req] if isinstance(req, str) else list(req)
                for r_id in req_list:
                    r_flag = flag_map.get(r_id, r_id)
                    if not state.get(r_flag, False):
                        trace_errors.append(f"Blocked {cid} at step {step_idx}: prior {r_id} unresolved")
                        break
            if cp.get("order_dependent") is True and step_idx > 1:
                trace_errors.append(f"Order-dependent gate hit at step {step_idx} for {cid}")
            # Require live node writer before flipping state
            if all_writers.get(fname):
                state[fname] = True
            resolved_count = sum(1 for v in state.values() if v)
            if not exit_triggered and resolved_count >= exit_threshold:
                exit_triggered = True
                exit_step = step_idx
            if cg_bonus_channel == "DIRECT_SENSOR" and resolved_count >= full_bonus:
                bonus_triggered = True
        return tuple(sorted(state.items())), exit_triggered, exit_step, bonus_triggered, trace_errors

    cp_ids = list(flag_map.keys())
    perms = list(itertools.permutations(cp_ids))
    baseline = None
    for perm in perms:
        final_state, exit_ok, exit_step, bonus_ok, t_errs = _run_stateful_trace(perm)
        if t_errs:
            errors.append(f"Order {perm} failed stateful guard: {t_errs[0]}")
            break
        outcome = (final_state, exit_ok, exit_step, bonus_ok)
        if baseline is None:
            baseline = outcome
        elif outcome != baseline:
            errors.append(f"Order {perm} diverged from baseline {baseline}: got {outcome}")
            break

    # 5. Verify INV-SEQ-MEM-01 blocks PROM/ALLY callbacks when act_2_boundary_crossed is false
    if isinstance(inv_mem, dict):
        blocked = set(inv_mem.get("blocked_callback_prefixes_when_false", []))
        for req in ("PROM", "ALLY"):
            if req not in blocked:
                errors.append(f"INV-SEQ-MEM-01 must block {req} callbacks when act_2_boundary_crossed == false")
        if inv_mem.get("guard_flag") != "act_2_boundary_crossed":
            errors.append("INV-SEQ-MEM-01 guard_flag must be act_2_boundary_crossed")

    return {
        "ok": len(errors) == 0,
        "permutations_checked": len(perms),
        "inv_seq_clue_01": inv_clue_ok,
        "inv_seq_mem_01": inv_mem_ok,
        "errors": errors,
    }

def _edge_tb_matches(edge: dict[str, Any], tb: int) -> bool:
    clauses = edge.get("condition_ast", {}).get("clauses", [])
    tb_clauses = [c for c in clauses if c.get("flag") == "teaching_balance"]
    if not tb_clauses:
        return False
    for c in tb_clauses:
        cmp_op = c.get("cmp")
        val_num = c.get("value")
        if cmp_op == ">=":
            if not (tb >= val_num):
                return False
        elif cmp_op == "<=":
            if not (tb <= val_num):
                return False
        elif cmp_op == "==":
            if not (tb == val_num):
                return False
        elif cmp_op == ">":
            if not (tb > val_num):
                return False
        elif cmp_op == "<":
            if not (tb < val_num):
                return False
        else:
            return False
    return True


def check_ending_band_disjointness(graph_data: dict[str, Any], slice_06_data: dict[str, Any]) -> dict[str, Any]:
    """GAP-SUBN-05: Sweep teaching_balance in [-100, 100] verifying disjoint bands and E-58/E-61/E-64 parity."""
    errors: list[str] = []
    overlaps: list[int] = []
    gaps: list[int] = []
    edge_mismatches: list[str] = []

    pec = slice_06_data.get("post_ending_contract", {})
    bands = pec.get("teaching_balance_bands")
    if not isinstance(bands, dict):
        return {
            "ok": False,
            "points_checked": 0,
            "overlaps": [],
            "gaps": [],
            "edge_mismatches": [],
            "errors": ["Missing post_ending_contract.teaching_balance_bands in slice_06"],
        }

    required_keys = ("E1", "E2", "E3")
    for k in required_keys:
        rng = bands.get(k)
        if not (isinstance(rng, list) and len(rng) == 2 and isinstance(rng[0], int) and isinstance(rng[1], int)):
            errors.append(f"Invalid teaching_balance_bands[{k!r}]: {rng!r}")
            return {
                "ok": False,
                "points_checked": 0,
                "overlaps": [],
                "gaps": [],
                "edge_mismatches": [],
                "errors": errors,
            }

    edge_map = {e.get("Edge_ID"): e for e in graph_data.get("edges", []) if e.get("Edge_ID")}
    ending_to_edge = {"E1": "E-58", "E2": "E-61", "E3": "E-64"}
    for end_key, edge_id in ending_to_edge.items():
        if edge_id not in edge_map:
            errors.append(f"Missing required ending edge {edge_id} in graph_data")

    points_checked = 0
    for tb in range(-100, 101):
        points_checked += 1
        matched = [k for k in required_keys if bands[k][0] <= tb <= bands[k][1]]
        if len(matched) == 0:
            gaps.append(tb)
        elif len(matched) > 1:
            overlaps.append(tb)

        for end_key, edge_id in ending_to_edge.items():
            edge = edge_map.get(edge_id)
            if edge is None:
                continue
            in_band = end_key in matched
            in_edge = _edge_tb_matches(edge, tb)
            if in_band != in_edge:
                edge_mismatches.append(f"tb={tb} {end_key}/{edge_id}: band={in_band} edge={in_edge}")

    if gaps:
        errors.append(f"Gaps in teaching_balance_bands: {gaps[:10]}")
    if overlaps:
        errors.append(f"Overlaps in teaching_balance_bands: {overlaps[:10]}")
    if edge_mismatches:
        errors.append(f"Edge parity mismatches: {edge_mismatches[:5]}")

    return {
        "ok": len(errors) == 0,
        "points_checked": points_checked,
        "overlaps": overlaps,
        "gaps": gaps,
        "edge_mismatches": edge_mismatches,
        "errors": errors,
    }


def check_tech_tree_graph(graph_data: dict[str, Any]) -> dict[str, Any]:
    """GAP-SUBN-06: Validate tech_tree_graph integrity, DAG acyclicity, scan bounds [1,3], zero orphans, source_ref."""
    from collections import deque

    errors: list[str] = []
    ttg = graph_data.get("tech_tree_graph")
    if not isinstance(ttg, dict):
        return {
            "ok": False,
            "node_count": 0,
            "edge_count": 0,
            "acyclic": False,
            "orphans": [],
            "errors": ["Missing tech_tree_graph in graph_data"],
        }

    top_ref = ttg.get("source_ref")
    if not isinstance(top_ref, str) or not top_ref.strip():
        errors.append("tech_tree_graph missing non-empty source_ref")

    for req_field in ("checksum_recovery_mode", "ip_seal_gate", "closed_loop_invariant"):
        val_str = ttg.get(req_field)
        if not isinstance(val_str, str) or not val_str.strip():
            errors.append(f"tech_tree_graph missing non-empty {req_field}")
    cli = str(ttg.get("closed_loop_invariant", ""))
    if "LANE-H" not in cli:
        errors.append("closed_loop_invariant must reference LANE-H")

    nodes = ttg.get("nodes", [])
    edges = ttg.get("edges", [])
    if not isinstance(nodes, list) or len(nodes) == 0:
        errors.append("tech_tree_graph.nodes must be a non-empty list")
        return {
            "ok": False,
            "node_count": 0,
            "edge_count": len(edges) if isinstance(edges, list) else 0,
            "acyclic": False,
            "orphans": [],
            "errors": errors,
        }

    node_ids: set[str] = set()
    root_ids: set[str] = set()
    for n in nodes:
        nid = n.get("node_id")
        if not isinstance(nid, str) or not nid.strip():
            errors.append(f"Node missing valid node_id: {n!r}")
            continue
        if nid in node_ids:
            errors.append(f"Duplicate node_id in tech_tree_graph: {nid}")
        node_ids.add(nid)
        if n.get("is_root"):
            root_ids.add(nid)
        scans = n.get("fragment_scans_required")
        if not (isinstance(scans, int) and not isinstance(scans, bool) and 1 <= scans <= 3):
            errors.append(f"Node {nid} fragment_scans_required out of [1, 3]: {scans!r}")
        nref = n.get("source_ref")
        if not isinstance(nref, str) or not nref.strip():
            errors.append(f"Node {nid} missing non-empty source_ref")

    adj: dict[str, list[str]] = {nid: [] for nid in node_ids}
    indeg: dict[str, int] = {nid: 0 for nid in node_ids}

    for idx, e in enumerate(edges):
        src_id = e.get("from")
        dst_id = e.get("to")
        if src_id not in node_ids:
            errors.append(f"Edge {idx} references unknown from node: {src_id!r}")
            continue
        if dst_id not in node_ids:
            errors.append(f"Edge {idx} references unknown to node: {dst_id!r}")
            continue
        scans = e.get("fragment_scans_required")
        if not (isinstance(scans, int) and not isinstance(scans, bool) and 1 <= scans <= 3):
            errors.append(f"Edge {idx} ({src_id}->{dst_id}) fragment_scans_required out of [1, 3]: {scans!r}")
        eref = e.get("source_ref")
        if not isinstance(eref, str) or not eref.strip():
            errors.append(f"Edge {idx} ({src_id}->{dst_id}) missing non-empty source_ref")
        adj[src_id].append(dst_id)
        indeg[dst_id] += 1

    # Zero orphan blueprints: every non-root node must have indeg >= 1
    orphans = sorted(nid for nid in node_ids if nid not in root_ids and indeg[nid] == 0)
    if orphans:
        errors.append(f"Orphan blueprints detected: {orphans}")

    # DAG acyclicity via Kahn's algorithm
    q = deque(nid for nid in node_ids if indeg[nid] == 0)
    visited = 0
    while q:
        cur = q.popleft()
        visited += 1
        for nxt in adj[cur]:
            indeg[nxt] -= 1
            if indeg[nxt] == 0:
                q.append(nxt)
    acyclic = visited == len(node_ids)
    if not acyclic:
        errors.append("Cycle detected in tech_tree_graph DAG")

    return {
        "ok": len(errors) == 0,
        "node_count": len(node_ids),
        "edge_count": len(edges),
        "acyclic": acyclic,
        "orphans": orphans,
        "errors": errors,
    }


if __name__ == "__main__":
    main()
