#!/usr/bin/env python3
"""Fail-closed ending-axis independence, precedence-order, and EP-SLOT-01..06 JSON verifier."""
import json
import re
from itertools import combinations
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
GRAPH = ROOT / "graph" / "storyline.json"
SLICE_06 = ROOT / "data" / "slices" / "slice_06_act3_endings_matrix_r20.json"
CONSTANTS = ROOT / "assets" / "constants.json"

EP_SLOTS = [f"EP-SLOT-0{i}" for i in range(1, 7)]
REQUIRED_ENDINGS = [
    "N-END-E1",
    "N-END-E2",
    "N-END-E3",
    "N-END-E4",
    "N-END-SOLO",
    "N-END-ABORT",
    "N-END-STALEMATE",
]
CORE_DISJOINT_PAIRS = [
    ("N-END-E1", "N-END-E2"),
    ("N-END-E1", "N-END-E3"),
    ("N-END-E2", "N-END-E3"),
    ("N-END-SOLO", "N-END-ABORT"),
]
NODE_TO_SHORT = {
    "N-END-E1": "E1",
    "N-END-E2": "E2",
    "N-END-E3": "E3",
    "N-END-E4": "E4",
    "N-END-SOLO": "SOLO_INTACT",
    "N-END-ABORT": "ABORT_SCUTTLE",
    "N-END-STALEMATE": "STALEMATE_FALLBACK",
}


def _parse_precedence(raw: str) -> list[str]:
    if not raw or not isinstance(raw, str):
        return []
    return [tok.strip() for tok in raw.split(">") if tok.strip()]


def _clauses_satisfiable(clauses: list[dict[str, Any]]) -> bool:
    """Exact conjunction satisfiability over boolean/numeric equality and inequality clauses."""
    bool_eq: dict[str, bool] = {}
    num_lo: dict[str, tuple[float, bool]] = {}  # flag -> (val, inclusive)
    num_hi: dict[str, tuple[float, bool]] = {}
    num_eq: dict[str, float] = {}
    num_ne: dict[str, set[float]] = {}

    for c in clauses:
        flag = str(c.get("flag", ""))
        cmp_op = str(c.get("cmp", ""))
        val = c.get("value")
        if isinstance(val, bool):
            if cmp_op == "==":
                if flag in bool_eq and bool_eq[flag] != val:
                    return False
                bool_eq[flag] = val
            elif cmp_op == "!=":
                target = not val
                if flag in bool_eq and bool_eq[flag] != target:
                    return False
                bool_eq[flag] = target
            else:
                return False
        elif isinstance(val, (int, float)):
            fval = float(val)
            if cmp_op == "==":
                if flag in num_eq and num_eq[flag] != fval:
                    return False
                num_eq[flag] = fval
            elif cmp_op == "!=":
                num_ne.setdefault(flag, set()).add(fval)
            elif cmp_op in (">=", ">"):
                inc = cmp_op == ">="
                if flag not in num_lo:
                    num_lo[flag] = (fval, inc)
                else:
                    old_v, old_inc = num_lo[flag]
                    if fval > old_v or (fval == old_v and not inc and old_inc):
                        num_lo[flag] = (fval, inc)
            elif cmp_op in ("<=", "<"):
                inc = cmp_op == "<="
                if flag not in num_hi:
                    num_hi[flag] = (fval, inc)
                else:
                    old_v, old_inc = num_hi[flag]
                    if fval < old_v or (fval == old_v and not inc and old_inc):
                        num_hi[flag] = (fval, inc)
            else:
                return False

    for flag, eq_v in num_eq.items():
        if eq_v in num_ne.get(flag, set()):
            return False
        if flag in num_lo:
            lo_v, lo_inc = num_lo[flag]
            if eq_v < lo_v or (eq_v == lo_v and not lo_inc):
                return False
        if flag in num_hi:
            hi_v, hi_inc = num_hi[flag]
            if eq_v > hi_v or (eq_v == hi_v and not hi_inc):
                return False

    for flag in set(num_lo) & set(num_hi):
        lo_v, lo_inc = num_lo[flag]
        hi_v, hi_inc = num_hi[flag]
        if lo_v > hi_v:
            return False
        if lo_v == hi_v and (not lo_inc or not hi_inc):
            return False
        if lo_v == hi_v and lo_v in num_ne.get(flag, set()):
            return False

    return True


def _subsumes(hi_clauses: list[dict[str, Any]], lo_clauses: list[dict[str, Any]]) -> bool:
    """Return True if every state satisfying lo_clauses also satisfies hi_clauses."""
    hi_sigs = {(str(c.get("flag")), str(c.get("cmp")), json.dumps(c.get("value"))) for c in hi_clauses}
    lo_sigs = {(str(c.get("flag")), str(c.get("cmp")), json.dumps(c.get("value"))) for c in lo_clauses}
    return hi_sigs.issubset(lo_sigs)


def _verify_ep_slots() -> tuple[dict[str, bool], list[str]]:
    errors: list[str] = []
    slice_slots: dict[str, dict[str, Any]] = {}
    const_slots: dict[str, dict[str, Any]] = {}

    if not SLICE_06.exists():
        errors.append("missing_slice_06_json")
    else:
        s6 = json.loads(SLICE_06.read_text(encoding="utf-8"))
        raw_list = s6.get("post_ending_contract", {}).get("ep_slots", [])
        if not isinstance(raw_list, list):
            errors.append("slice_06_ep_slots_not_list")
        else:
            for item in raw_list:
                if isinstance(item, dict) and item.get("slot_id"):
                    slice_slots[str(item["slot_id"])] = item

    if not CONSTANTS.exists():
        errors.append("missing_constants_json")
    else:
        c = json.loads(CONSTANTS.read_text(encoding="utf-8"))
        raw_c = c.get("ep_slots", [])
        if not isinstance(raw_c, list):
            errors.append("constants_ep_slots_not_list")
        else:
            for item in raw_c:
                if isinstance(item, dict) and item.get("slot_id"):
                    const_slots[str(item["slot_id"])] = item

    ep_coverage: dict[str, bool] = {}
    for sid in EP_SLOTS:
        in_s6 = sid in slice_slots
        in_c = sid in const_slots
        valid = in_s6 and in_c
        if valid:
            s_axis = str(slice_slots[sid].get("required_axis", "")).strip()
            c_axis = str(const_slots[sid].get("required_axis", "")).strip()
            s_title = str(slice_slots[sid].get("title", "")).strip()
            c_title = str(const_slots[sid].get("title", "")).strip()
            if not s_axis or not c_axis or s_axis != c_axis:
                valid = False
                errors.append(f"{sid}:required_axis_mismatch")
            if not s_title or not c_title:
                valid = False
                errors.append(f"{sid}:missing_title")
        else:
            if not in_s6:
                errors.append(f"{sid}:missing_in_slice_06")
            if not in_c:
                errors.append(f"{sid}:missing_in_constants")
        ep_coverage[sid] = valid

    return ep_coverage, errors


def main() -> int:
    data = json.loads(GRAPH.read_text(encoding="utf-8"))
    endings: list[tuple[str, str, str, list[dict[str, Any]]]] = []
    for e in data.get("edges", []):
        to_n = str(e.get("target") or e.get("to", ""))
        if to_n.startswith("N-END-") and isinstance(e.get("condition_ast"), dict):
            cond = e["condition_ast"]
            clauses = cond.get("clauses", [])
            if not isinstance(clauses, list):
                clauses = []
            sig = json.dumps(cond, sort_keys=True)
            endings.append((to_n, str(e.get("source") or e.get("from", "")), sig, clauses))

    present_nodes = sorted({t for t, _, _, _ in endings})
    missing_endings = [n for n in REQUIRED_ENDINGS if n not in present_nodes]

    identical_pairs = []
    for (a_to, a_fr, a_sig, _), (b_to, b_fr, b_sig, _) in combinations(endings, 2):
        if a_to != b_to and a_sig == b_sig:
            identical_pairs.append([f"{a_fr}->{a_to}", f"{b_fr}->{b_to}"])

    # Load declared precedence order from slice_06 JSON
    s6_data = json.loads(SLICE_06.read_text(encoding="utf-8")) if SLICE_06.exists() else {}
    prec_raw = (
        s6_data.get("post_ending_contract", {})
        .get("ending_depth_classification", {})
        .get("precedence_order", "")
    )
    prec_list = _parse_precedence(prec_raw)
    prec_rank = {tok: idx for idx, tok in enumerate(prec_list)}

    by_node: dict[str, list[dict[str, Any]]] = {t: cl for t, _, _, cl in endings}
    core_overlap_failures = []
    for a, b in CORE_DISJOINT_PAIRS:
        if a in by_node and b in by_node:
            if _clauses_satisfiable(by_node[a] + by_node[b]):
                core_overlap_failures.append([a, b])

    jointly_satisfiable_pairs = []
    precedence_masked_endings = []
    for (a_to, _, _, a_cl), (b_to, _, _, b_cl) in combinations(endings, 2):
        if a_to == b_to:
            continue
        if _clauses_satisfiable(a_cl + b_cl):
            a_key = NODE_TO_SHORT.get(a_to, a_to)
            b_key = NODE_TO_SHORT.get(b_to, b_to)
            resolved_by_prec = (a_key in prec_rank and b_key in prec_rank and prec_rank[a_key] != prec_rank[b_key])
            entry = {
                "pair": [a_to, b_to],
                "precedence_resolved": resolved_by_prec,
            }
            if resolved_by_prec:
                hi, hi_cl, lo, lo_cl = (
                    (a_to, a_cl, b_to, b_cl)
                    if prec_rank[a_key] < prec_rank[b_key]
                    else (b_to, b_cl, a_to, a_cl)
                )
                entry["higher_precedence"] = hi
                if _subsumes(hi_cl, lo_cl):
                    precedence_masked_endings.append({"masked": lo, "masked_by": hi})
            jointly_satisfiable_pairs.append(entry)

    # Ensure each ending predicate itself is satisfiable
    unsatisfiable_endings = [t for t, _, _, cl in endings if not _clauses_satisfiable(cl)]

    ep_found, ep_errors = _verify_ep_slots()
    ep_all_ok = all(ep_found.values()) and not ep_errors

    fail_reasons = []
    if missing_endings:
        fail_reasons.append("missing_required_endings")
    if identical_pairs:
        fail_reasons.append("identical_cross_ending_pairs")
    if core_overlap_failures:
        fail_reasons.append("core_disjoint_pair_overlap")
    if precedence_masked_endings:
        fail_reasons.append("precedence_masking_overlap")
    if unsatisfiable_endings:
        fail_reasons.append("unsatisfiable_ending_predicate")
    if not ep_all_ok:
        fail_reasons.append("ep_slot_json_verification_failed")

    out = {
        "graph": "graph/storyline.json",
        "ending_edges_checked": len(endings),
        "distinct_ending_nodes": present_nodes,
        "missing_required_endings": missing_endings,
        "distinct_predicate_signatures": len({s for _, _, s, _ in endings}),
        "identical_cross_ending_pairs": identical_pairs,
        "declared_precedence_order": prec_raw,
        "core_disjoint_overlap_failures": core_overlap_failures,
        "jointly_satisfiable_pairs": jointly_satisfiable_pairs,
        "precedence_masked_endings": precedence_masked_endings,
        "unsatisfiable_endings": unsatisfiable_endings,
        "ep_slot_coverage": ep_found,
        "ep_slots_present_count": sum(1 for v in ep_found.values() if v),
        "ep_slot_errors": ep_errors,
        "fail_reasons": fail_reasons,
        "status": "OK" if not fail_reasons else "FAIL",
    }
    print(json.dumps(out, indent=2))
    return 0 if not fail_reasons else 1


if __name__ == "__main__":
    raise SystemExit(main())
