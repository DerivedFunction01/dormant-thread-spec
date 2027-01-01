#!/usr/bin/env python3
"""Reconciliation pass for the dormant loop (ADR-024).

Re-derives every value registered in loop/derived-values.json from its
source of truth and convicts drift, instead of restating stored values.
Also runs the duplication census over the programme's standing surfaces:
duplicated standing values and repeated standing text of the classes the
register names, each reported with its surfaces.

Usage:
  python3 tools/reconciliation.py [--root <repo>] [--payload-dir <dir>]

Payload inputs are declared, not assumed: the core payload and its
manifest are read from --payload-dir (default: the plan workspace's
payload-reconcile copies). An absent payload input is reported ABSENT,
never as a pass.

Exit code: 0 when no recompute conviction and no unregistered
duplication stands; 1 otherwise. Report-only census findings do not
move the exit code.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from typing import Any

DEFAULT_PAYLOAD_DIR = (
    Path.home() / "workspace" / "gemini-dormant-repo-plan" / "payload-reconcile"
)
PAYLOAD_NAME = "dormant-thread-core-payload.json"
MANIFEST_NAME = "tasks-manifest.json"
ROLE_FOLDER = {
    "manager": "manager",
    "narrative": "narrative",
    "playthrough": "playthrough",
    "sim_harness": "sim-harness",
    "systems": "systems",
    "verifier": "verifier",
    "world_merger": "world-merger",
}
ROSTER_IDS = [
    "SEED-BOTW-CAPTURED-MEMORIES",
    "SEED-SUBNAUTICA-DATABANK",
    "SEED-FRIEREN-CORE",
    "SEED-MUSHOKU-TENSEI-CORE",
]

# verdicts: PASS, DRIFT (conviction), ABSENT, UNVERIFIED, COVERED, DECLARED
CONVICTING = {"DRIFT", "STALE-BASIS"}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def tally_records(records: list[dict[str, Any]]) -> dict[str, Any]:
    """Mirror the ledger tool's tally semantics exactly (every record;
    state falling back to status; finding class falling back to type)."""
    by_state: Counter[str] = Counter()
    by_finding_class: Counter[str] = Counter()
    for row in records:
        state_val = row.get("state") or row.get("status") or "unknown"
        by_state[str(state_val)] += 1
        fclass = row.get("finding_class") or row.get("type")
        if fclass:
            by_finding_class[str(fclass)] += 1
    return {
        "total": len(records),
        "by_state": dict(sorted(by_state.items())),
        "by_finding_class": dict(sorted(by_finding_class.items())),
    }


def parse_jsonl(text: str) -> list[dict[str, Any]]:
    return [json.loads(line) for line in text.splitlines() if line.strip()]


class Pass:
    def __init__(self, root: Path, payload_dir: Path) -> None:
        self.root = root
        self.payload_dir = payload_dir
        self.results: list[tuple[str, str, str]] = []  # (entry, verdict, detail)
        self._payload: dict[str, Any] | None = None
        self._manifest: dict[str, Any] | None = None
        self._payload_state: str | None = None

    # ---------- shared inputs ----------

    def head_commit(self) -> str | None:
        try:
            out = subprocess.run(
                ["git", "-C", str(self.root), "rev-parse", "HEAD"],
                capture_output=True, text=True, check=True,
            )
            return out.stdout.strip()
        except (subprocess.CalledProcessError, OSError):
            return None

    def git_show(self, spec: str) -> bytes | None:
        try:
            out = subprocess.run(
                ["git", "-C", str(self.root), "show", spec],
                capture_output=True, check=True,
            )
            return out.stdout
        except (subprocess.CalledProcessError, OSError):
            return None

    def payload(self) -> tuple[dict[str, Any] | None, dict[str, Any] | None, str]:
        """Return (payload, manifest, state) with state ok/absent/bad."""
        if self._payload_state is not None:
            return self._payload, self._manifest, self._payload_state
        p_path = self.payload_dir / PAYLOAD_NAME
        m_path = self.payload_dir / MANIFEST_NAME
        if not p_path.is_file() or not m_path.is_file():
            self._payload_state = "absent"
            return None, None, "absent"
        try:
            self._payload = json.loads(p_path.read_text(encoding="utf-8"))
            self._manifest = json.loads(m_path.read_text(encoding="utf-8"))
            self._payload_state = "ok"
        except (json.JSONDecodeError, OSError):
            self._payload_state = "bad"
        return self._payload, self._manifest, self._payload_state

    def payload_gate(self, entry: str) -> bool:
        """True when payload inputs are usable; otherwise records the verdict."""
        _, _, state = self.payload()
        if state == "ok":
            return True
        verdict = "ABSENT" if state == "absent" else "UNVERIFIED"
        detail = (
            f"payload input not present at {self.payload_dir} (declared input, not a pass)"
            if state == "absent"
            else f"payload input at {self.payload_dir} does not parse"
        )
        self.results.append((entry, verdict, detail))
        return False

    def manifest_dormant_entry(self, manifest: dict[str, Any]) -> dict[str, Any] | None:
        for entry in manifest.get("payloads", []):
            if entry.get("project") == "Dormant Thread":
                return entry
        return None

    def record(self, entry: str, verdict: str, detail: str) -> None:
        self.results.append((entry, verdict, detail))

    # ---------- recompute checks, one per register entry ----------

    def check_dv01(self) -> None:
        rows = parse_jsonl((self.root / "ledger/defects.jsonl").read_text(encoding="utf-8"))
        want = tally_records(rows)
        face = (self.root / "ledger/STATUS.md").read_text(encoding="utf-8")
        m = re.search(r"Total rows: (\d+)", face)
        got_total = int(m.group(1)) if m else None
        got_state = {
            k: int(v)
            for k, v in re.findall(r"^- ([a-z_]+): (\d+)$", face.split("## By finding class")[0], re.M)
        }
        problems = []
        if got_total != want["total"]:
            problems.append(f"STATUS total {got_total} != recomputed {want['total']}")
        if got_state != want["by_state"]:
            problems.append(f"STATUS by-state {got_state} != recomputed {want['by_state']}")
        self.record("DV-01", "DRIFT" if problems else "PASS",
                    "; ".join(problems) if problems else
                    f"STATUS tally matches recompute ({want['total']} rows)")

    def check_dv02(self) -> None:
        want = sha256_bytes((self.root / "ledger/defects.jsonl").read_bytes())
        face = (self.root / "ledger/STATUS.md").read_text(encoding="utf-8")
        m = re.search(r"Configuration fingerprint: ([0-9a-f]{64})", face)
        got = m.group(1) if m else None
        self.record("DV-02", "PASS" if got == want else "DRIFT",
                    "STATUS fingerprint matches the ledger bytes" if got == want
                    else f"STATUS fingerprint {got} != recomputed {want}")

    def check_dv03(self) -> None:
        if not self.payload_gate("DV-03"):
            return
        payload, _, _ = self.payload()
        assert payload is not None
        last_eval = payload["roles"]["builder_arbitrator"]["scaling_formula"]["last_evaluation"]
        basis = last_eval.get("repo_commit")
        raw = self.git_show(f"{basis}:ledger/defects.jsonl") if basis else None
        if raw is None:
            self.record("DV-03", "UNVERIFIED",
                        f"ledger at the payload's basis commit {basis} is not readable through git")
            return
        at_basis = tally_records(parse_jsonl(raw.decode("utf-8")))
        stored = {
            "closed": last_eval.get("N_closed"),
            "implemented_unverified": last_eval.get("N_implemented_unverified"),
            "open": last_eval.get("N_open"),
            "todo": last_eval.get("N_todo"),
        }
        want = {k: at_basis["by_state"].get(k, 0) for k in stored}
        problems = []
        if stored != want:
            problems.append(f"payload counts {stored} != tally at its basis {basis[:8]} {want}")
        head = self.head_commit()
        verdict = "DRIFT" if problems else "PASS"
        detail = "; ".join(problems)
        if head and basis and head != basis:
            live = tally_records(parse_jsonl(
                (self.root / "ledger/defects.jsonl").read_text(encoding="utf-8")))
            verdict = "STALE-BASIS" if verdict == "PASS" else verdict
            detail = (detail + "; " if detail else "") + (
                f"basis {basis[:8]} is behind head {head[:8]}; live tally "
                f"{live['total']} rows against the payload's basis tally {at_basis['total']}; "
                "cure is the restatement that rides the sync")
        self.record("DV-03", verdict, detail or f"payload counts match the tally at basis {basis[:8]}")

    def _wakes_per_hour(self, cadence: str) -> float | None:
        m = re.match(r"every_(\d+)([mh])", cadence or "")
        if not m:
            return None
        n, unit = int(m.group(1)), m.group(2)
        return 60.0 / n if unit == "m" else 1.0 / n

    def _schedule_figures(self) -> dict[str, Any]:
        config = json.loads((self.root / "loop/config.json").read_text(encoding="utf-8"))
        total = 0.0
        review = 0.0
        for role in config["roles"].values():
            cadence = role.get("cadence")
            if not cadence:
                continue
            wakes = self._wakes_per_hour(cadence)
            if wakes is None:
                continue
            total += wakes
            if role.get("layer") == "review_coordination":
                review += wakes
        share = round(100.0 * review / total, 1) if total else 0.0
        corpus = config.get("analysis_corpus_manifest", {})
        corpus_count = len(corpus.get("files", [])) + len(corpus.get("non_file_surfaces", []))
        return {"total": total, "review": review, "share": share, "corpus": corpus_count}

    def check_dv04(self) -> None:
        want = self._schedule_figures()
        face = (self.root / "loop/schedule_inventory.md").read_text(encoding="utf-8")
        m = re.search(
            r"Total declared wakes: ([\d.]+) per hour; review-layer wakes: ([\d.]+) per hour; "
            r"review share ([\d.]+) percent", face)
        c = re.search(r"Analysis corpus count: (\d+) files", face)
        problems = []
        if not m:
            problems.append("inventory total line not found in its declared form")
        else:
            got = {"total": float(m.group(1)), "review": float(m.group(2)),
                   "share": float(m.group(3))}
            for key in ("total", "review", "share"):
                if got[key] != want[key]:
                    problems.append(f"inventory {key} {got[key]} != recomputed {want[key]}")
        if not c or int(c.group(1)) != want["corpus"]:
            problems.append(f"inventory corpus count {c.group(1) if c else None} != recomputed {want['corpus']}")
        self.record("DV-04", "DRIFT" if problems else "PASS",
                    "; ".join(problems) if problems else
                    f"schedule figures match recompute ({want['total']} wakes/h, share {want['share']}%)")

    def check_dv05(self) -> None:
        config_bytes = (self.root / "loop/config.json").read_bytes()
        skills_dir = self.root / "skills"
        paths = sorted(
            p.parent.relative_to(self.root).as_posix()
            for p in skills_dir.rglob("SKILL.md")
        )
        h = hashlib.sha256()
        h.update(config_bytes)
        h.update(b"\n--skills--\n")
        h.update("\n".join(paths).encode("utf-8"))
        want = h.hexdigest()
        face = (self.root / "loop/schedule_inventory.md").read_text(encoding="utf-8")
        m = re.search(r"Input fingerprint: ([0-9a-f]{64})", face)
        got = m.group(1) if m else None
        self.record("DV-05", "PASS" if got == want else "DRIFT",
                    "inventory fingerprint matches its inputs" if got == want
                    else f"inventory fingerprint {got} != recomputed {want}")

    def check_dv06(self) -> None:
        spec = importlib.util.spec_from_file_location(
            "tasks_index", self.root / "tools/tasks_index.py")
        assert spec and spec.loader
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        derived = {t["folder"]: t for t in module.load_tasks()}
        index = json.loads((self.root / "exports/tasks-index.json").read_text(encoding="utf-8"))
        problems = []
        indexed = {t["folder"]: t["sha256"] for t in index["tasks"]}
        for folder, task in derived.items():
            if indexed.get(folder) != task["sha256"]:
                problems.append(f"tasks-index hash for {folder} is stale")
        for folder in indexed:
            if folder not in derived:
                problems.append(f"tasks-index carries {folder}, which has no task file")
        export = json.loads((self.root / "bindings/gemini/export.json").read_text(encoding="utf-8"))
        for schedule in export.get("schedules", []):
            folder = schedule["task_folder"]
            body_hash = sha256_bytes(schedule["body"].encode("utf-8"))
            if folder in derived and body_hash != derived[folder]["sha256"]:
                problems.append(f"gemini export body for {folder} differs from the task file")
        self.record("DV-06", "DRIFT" if problems else "PASS",
                    "; ".join(problems) if problems else
                    "tasks index and gemini export match the task files")

    def check_dv07(self) -> None:
        if not self.payload_gate("DV-07"):
            return
        payload, _, _ = self.payload()
        assert payload is not None
        problems = []
        for role, role_data in payload["roles"].items():
            if "task_md_sha256" not in role_data:
                continue
            path = self.root / "tasks" / ROLE_FOLDER[role] / "TASK.md"
            want = sha256_bytes(path.read_bytes())
            if role_data["task_md_sha256"] != want:
                problems.append(f"{role} task_md_sha256 is stale against tasks/{ROLE_FOLDER[role]}/TASK.md")
        self.record("DV-07", "DRIFT" if problems else "PASS",
                    "; ".join(problems) if problems else
                    "payload task hashes match the task files")

    def check_dv08(self) -> None:
        if not self.payload_gate("DV-08"):
            return
        payload, manifest, _ = self.payload()
        assert payload is not None and manifest is not None
        want = sha256_bytes((self.root / "tasks/SHARED-CONTRACT.md").read_bytes())
        copies = {"payload shared": payload["shared"].get("shared_contract_sha256"),
                  "manifest": manifest.get("shared_contract_sha256")}
        for role, role_data in payload["roles"].items():
            if "shared_contract_sha256" in role_data:
                copies[f"payload role {role}"] = role_data["shared_contract_sha256"]
        bad = [name for name, value in copies.items() if value != want]
        self.record("DV-08", "DRIFT" if bad else "PASS",
                    f"shared_contract_sha256 copies disagreeing with the source: {bad}" if bad
                    else f"all {len(copies)} shared-contract hash copies match the source")

    def check_dv09(self) -> None:
        if not self.payload_gate("DV-09"):
            return
        payload, manifest, _ = self.payload()
        assert payload is not None and manifest is not None
        want = sha256_bytes((self.root / "docs/specs/CODE-ENFORCEMENT-SPEC.md").read_bytes())
        copies = {"payload shared": payload["shared"].get("code_enforcement_spec_sha256"),
                  "manifest": manifest.get("code_enforcement_spec_sha256")}
        bad = [name for name, value in copies.items() if value != want]
        self.record("DV-09", "DRIFT" if bad else "PASS",
                    f"code_enforcement_spec_sha256 copies disagreeing with the source: {bad}" if bad
                    else "both code-enforcement spec hash copies match the source")

    def check_dv10(self) -> None:
        if not self.payload_gate("DV-10"):
            return
        _, manifest, _ = self.payload()
        assert manifest is not None
        entry = self.manifest_dormant_entry(manifest)
        raw = (self.payload_dir / PAYLOAD_NAME).read_bytes()
        if entry is None:
            self.record("DV-10", "DRIFT", "manifest carries no Dormant Thread payload entry")
            return
        problems = []
        if entry.get("file_sha256") != sha256_bytes(raw):
            problems.append("manifest file_sha256 does not match the local payload file")
        if entry.get("size_bytes") != len(raw):
            problems.append(f"manifest size_bytes {entry.get('size_bytes')} != actual {len(raw)}")
        self.record("DV-10", "DRIFT" if problems else "PASS",
                    "; ".join(problems) if problems else
                    "manifest payload entry matches the local payload file")

    def check_dv11(self) -> None:
        if not self.payload_gate("DV-11"):
            return
        payload, manifest, _ = self.payload()
        assert payload is not None and manifest is not None
        entry = self.manifest_dormant_entry(manifest)
        if entry is None:
            self.record("DV-11", "DRIFT", "manifest carries no Dormant Thread payload entry")
            return
        problems = []
        if entry.get("role_hashes") != entry.get("role_prompt_sha256"):
            problems.append("manifest role_hashes and role_prompt_sha256 maps disagree")
        for role, value in (entry.get("role_hashes") or {}).items():
            payload_value = payload["roles"].get(role, {}).get("prompt_sha256")
            if payload_value != value:
                problems.append(f"manifest role hash for {role} disagrees with the payload")
        self.record("DV-11", "DRIFT" if problems else "PASS",
                    "; ".join(problems) if problems else
                    "manifest role hash maps agree with the payload, role by role")

    def check_dv12(self) -> None:
        if not self.payload_gate("DV-12"):
            return
        payload, _, _ = self.payload()
        assert payload is not None
        seeds = json.loads((self.root / "assets/seeds.json").read_text(encoding="utf-8"))
        seed_ids = {row["seed_id"] for row in seeds}
        copies = {
            "benchmark_seeds": payload["roles"]["meta_audit"].get("benchmark_seeds"),
            "required_seed_ids": payload["roles"]["meta_audit"].get("required_seed_ids"),
        }
        problems = []
        sets = {name: set(value or []) for name, value in copies.items()}
        if len({frozenset(s) for s in sets.values()}) > 1:
            problems.append(f"id-form roster copies disagree: { {k: sorted(v) for k, v in sets.items()} }")
        for name, values in sets.items():
            missing = values - seed_ids
            if missing:
                problems.append(f"{name} names seeds absent from assets/seeds.json: {sorted(missing)}")
        readme = (self.root / "docs/narrative_bible/README.md").read_text(encoding="utf-8")
        readme_ids = {sid for sid in ROSTER_IDS if sid in readme}
        challenger = json.loads(
            (self.root / "docs/instances/adversarial_challenger.json").read_text(encoding="utf-8"))
        challenger_text = json.dumps(challenger)
        challenger_ids = {sid for sid in ROSTER_IDS if sid in challenger_text}
        reference = sets["benchmark_seeds"]
        if readme_ids and readme_ids != reference:
            problems.append("README provenance line roster differs from the payload roster")
        if challenger_ids and challenger_ids != reference:
            problems.append("adversarial_challenger instance roster differs from the payload roster")
        self.record("DV-12", "DRIFT" if problems else "PASS",
                    "; ".join(problems) if problems else
                    "roster copies agree and every roster id stands in the seed register "
                    "(composition itself is the declared selection, not convicted)")

    def check_dv13(self) -> None:
        graph = json.loads((self.root / "graph/storyline.json").read_text(encoding="utf-8"))
        want = {"nodes": len(graph["nodes"]), "edges": len(graph["edges"]),
                "flags": len(graph["flags"])}
        problems = []
        if graph.get("counts") != want:
            problems.append(f"storyline counts field {graph.get('counts')} != array lengths {want}")
        index = json.loads((self.root / "exports/storyline/index.json").read_text(encoding="utf-8"))
        idx_counts = index.get("counts") or {
            k: index.get(k) for k in ("nodes", "edges", "flags")}
        if idx_counts != want:
            problems.append(f"storyline index counts {idx_counts} != recomputed {want}")
        readme = (self.root / "docs/narrative_bible/README.md").read_text(encoding="utf-8")
        m = re.search(r"\((\d+) nodes, (\d+) edges, (\d+) flags\)", readme)
        if m:
            prose = {"nodes": int(m.group(1)), "edges": int(m.group(2)), "flags": int(m.group(3))}
            if prose != want:
                problems.append(f"README prose tally {prose} != recomputed {want}")
        self.record("DV-13", "DRIFT" if problems else "PASS",
                    "; ".join(problems) if problems else
                    f"storyline tallies agree ({want['nodes']} nodes, {want['edges']} edges, {want['flags']} flags)")

    def check_dv14(self) -> None:
        zones = sum(1 for line in (self.root / "assets/zones.jsonl")
                    .read_text(encoding="utf-8").splitlines() if line.strip())
        routes = sum(1 for line in (self.root / "assets/routes.jsonl")
                     .read_text(encoding="utf-8").splitlines() if line.strip())
        readme = (self.root / "docs/narrative_bible/README.md").read_text(encoding="utf-8")
        problems = []
        zm = re.search(r"(\d+)-zone", readme)
        rm = re.search(r"(\d+)-edge", readme)
        if zm and int(zm.group(1)) != zones:
            problems.append(f"README zone count {zm.group(1)} != recomputed {zones}")
        if rm and int(rm.group(1)) != routes:
            problems.append(f"README route count {rm.group(1)} != recomputed {routes}")
        self.record("DV-14", "DRIFT" if problems else "PASS",
                    "; ".join(problems) if problems else
                    f"spatial tallies agree ({zones} zones, {routes} routes)")

    def check_dv15(self) -> None:
        problems = []
        checked = 0
        for case_file in ("tests/regression_cases_offline.json",
                          "docs/instances/regression_cases.json",
                          "tests/regression_cases_live_only.json"):
            path = self.root / case_file
            if not path.is_file():
                continue
            data = json.loads(path.read_text(encoding="utf-8"))
            cases = data["cases"] if isinstance(data, dict) else data
            for case in cases:
                pin = case.get("slice_sha256")
                if not pin:
                    continue
                checked += 1
                slice_path = self.root / case["slice_path"]
                if not slice_path.is_file():
                    problems.append(f"{case_file} case {case.get('id')}: slice {case['slice_path']} absent")
                elif sha256_bytes(slice_path.read_bytes()) != pin:
                    problems.append(f"{case_file} case {case.get('id')}: pin is stale against {case['slice_path']}")
        self.record("DV-15", "DRIFT" if problems else "PASS",
                    "; ".join(problems) if problems else f"all {checked} slice pins match their slices")

    def check_dv16(self) -> None:
        if not self.payload_gate("DV-16"):
            return
        payload, manifest, _ = self.payload()
        assert payload is not None and manifest is not None
        entry = self.manifest_dormant_entry(manifest) or {}
        pointers = {
            "payload latest_checkpoint.pointer_name":
                payload["shared"]["latest_checkpoint"].get("pointer_name"),
            "payload active_bundle_promotion_policy.active_bundle_filename":
                payload["shared"]["active_bundle_promotion_policy"].get("active_bundle_filename"),
            "payload canonical_prevention_checks.active_bundle_filename":
                payload["shared"]["canonical_prevention_checks"].get("active_bundle_filename"),
            "payload evaluation_contract.base_commit":
                payload["shared"]["evaluation_contract"].get("base_commit"),
            "manifest dormant entry base_commit": entry.get("base_commit"),
            "manifest top-level base_commit": manifest.get("base_commit"),
        }
        active = manifest.get("active_bundle")
        if isinstance(active, dict):
            pointers["manifest active_bundle.filename"] = active.get("filename")
        bad = {name: value for name, value in pointers.items()
               if not (isinstance(value, str) and value.startswith("dynamic:"))}
        self.record("DV-16", "DRIFT" if bad else "PASS",
                    f"pointer fields not in dynamic form: {bad}" if bad
                    else "every baseline pointer carries the dynamic form")

    def check_dv17(self) -> None:
        tool = self.root / "tools/instance_check.py"
        try:
            res = subprocess.run(
                [sys.executable, str(tool), "--check"],
                cwd=str(self.root), capture_output=True, text=True, check=False)
        except OSError as exc:
            self.record("DV-17", "UNVERIFIED", f"instance checker could not run: {exc}")
            return
        if res.returncode == 0:
            self.record("DV-17", "PASS", "instance derived views are current (instance_check --check)")
        else:
            stale = [line for line in (res.stdout + res.stderr).splitlines() if "stale" in line]
            self.record("DV-17", "DRIFT",
                        "instance checker convicts: " + ("; ".join(stale) if stale else "exit 1"))

    def check_dv18(self) -> None:
        config = json.loads((self.root / "loop/config.json").read_text(encoding="utf-8"))
        corpus = config["analysis_corpus_manifest"]
        want = len(corpus.get("files", [])) + len(corpus.get("non_file_surfaces", []))
        got = corpus.get("enumeration_count")
        self.record("DV-18", "PASS" if got == want else "DRIFT",
                    f"enumeration_count {got} == manifest entries {want}; the corpus commit "
                    f"{corpus.get('commit', '')[:8]} is a declared founding pin, listed not convicted"
                    if got == want else
                    f"enumeration_count {got} != manifest entries {want}")

    def check_dv19(self) -> None:
        if not self.payload_gate("DV-19"):
            return
        payload, _, _ = self.payload()
        assert payload is not None
        config = json.loads((self.root / "loop/config.json").read_text(encoding="utf-8"))
        bounds = config["roles"]["builder_arbitrator"]["bounds"]
        instances = config["roles"]["extra_builder"]["instances"]
        want = {
            "min_builder_floor": bounds["min_builder_floor"],
            "max_builder_cap": bounds["max_builder_cap"],
            "min_schedule_floor": bounds["min_schedule_floor"],
        }
        problems = []
        if instances["floor"] != want["min_builder_floor"] or instances["cap"] != want["max_builder_cap"]:
            problems.append("config extra_builder instances disagree with the arbitrator bounds")
        policy = payload["shared"].get("builder_scaling_policy", {})
        got = {k: policy.get(k) for k in want}
        if got != want:
            problems.append(f"payload builder_scaling_policy {got} != config bounds {want}")
        params = (payload["roles"].get("builder_arbitrator", {})
                  .get("scaling_formula", {}).get("parameters", {}))
        param_got = {k: params[k] for k in want if k in params}
        if param_got and param_got != {k: want[k] for k in param_got}:
            problems.append(f"payload scaling parameters {param_got} != config bounds {want}")
        self.record("DV-19", "DRIFT" if problems else "PASS",
                    "; ".join(problems) if problems else
                    "builder pool bounds agree across the config and the payload copies")

    def check_dv20(self) -> None:
        self.record("DV-20", "COVERED",
                    "recompute of record is gate row L-07 (regeneration diff); "
                    "this pass names the coverage and returns no verdict of its own")

    # ---------- census ----------

    def census(self) -> tuple[list[str], list[str]]:
        """Return (convictions, report_only findings)."""
        convictions: list[str] = []
        findings: list[str] = []
        excluded_parts = {"archive", ".git"}
        excluded_files = {"ledger/STATUS.md", "loop/schedule_inventory.md",
                          "loop/derived-values.json", "tools/reconciliation.py",
                          "ledger/defects.jsonl", "loop/round_ledger.jsonl"}

        def standing_files() -> list[Path]:
            out = []
            for path in self.root.rglob("*"):
                if not path.is_file():
                    continue
                rel = path.relative_to(self.root)
                if any(part in excluded_parts for part in rel.parts):
                    continue
                if rel.as_posix() in excluded_files:
                    continue
                if rel.parts[:2] == ("ledger", "verification"):
                    continue
                if rel.parts[:2] == ("docs", "instances") and "-INDEX-" in rel.name:
                    continue
                if rel.parts[0] == "exports":
                    continue
                out.append(path)
            return out

        files = standing_files()
        texts: dict[str, str] = {}
        for path in files:
            if path.suffix in (".md", ".json", ".jsonl", ".py", ".txt"):
                try:
                    texts[path.relative_to(self.root).as_posix()] = path.read_text(encoding="utf-8")
                except (UnicodeDecodeError, OSError):
                    continue

        # C-ROSTER: surfaces carrying the full id-form roster
        registered_roster = {
            "docs/narrative_bible/README.md",
            "docs/instances/adversarial_challenger.json",
            "assets/seeds.json",  # the source register itself
        }
        for rel, text in texts.items():
            if all(sid in text for sid in ROSTER_IDS):
                if rel in registered_roster:
                    findings.append(f"C-ROSTER recorded: {rel} carries the id-form roster (registered)")
                else:
                    convictions.append(
                        f"C-ROSTER unregistered: {rel} carries the full id-form roster "
                        "and stands in no register entry")

        # C-POINTER: surfaces carrying the active-bundle pointer literal
        registered_pointer = set()  # repo-side: none expected; payload handled in DV-16
        for rel, text in texts.items():
            if "dormant-thread-spec-active-" in text:
                if rel in registered_pointer:
                    findings.append(f"C-POINTER recorded: {rel}")
                else:
                    convictions.append(
                        f"C-POINTER unregistered: {rel} restates the active-bundle pointer literal")

        # C-HASH: surfaces carrying the current derived hash values
        hash_values = {}
        sc = sha256_bytes((self.root / "tasks/SHARED-CONTRACT.md").read_bytes())
        hash_values["shared-contract hash"] = sc
        registered_hash = {"exports/tasks-index.json", "bindings/gemini/export.json"}
        for rel, text in texts.items():
            for label, value in hash_values.items():
                if value in text and rel not in registered_hash:
                    convictions.append(
                        f"C-HASH unregistered: {rel} restates the current {label} value")

        # C-TEXT: repeated standing lines across prose surfaces (report only)
        line_surfaces: dict[str, set[str]] = {}
        for rel, text in texts.items():
            if not rel.endswith(".md"):
                continue
            if rel.startswith(("docs/decisions/", "ledger/")):
                continue  # dated decision records and the ledger are records, not standing prose
            for line in text.splitlines():
                stripped = line.strip()
                if len(stripped) >= 80:
                    line_surfaces.setdefault(stripped, set()).add(rel)
        for line, surfaces in sorted(line_surfaces.items()):
            if len(surfaces) > 1:
                findings.append(
                    f"C-TEXT repeated standing line on {len(surfaces)} surfaces "
                    f"({', '.join(sorted(surfaces))}): {line[:100]}...")
        return convictions, findings

    # ---------- driver ----------

    def run(self) -> int:
        register = json.loads(
            (self.root / "loop/derived-values.json").read_text(encoding="utf-8"))
        checks = {
            "DV-01": self.check_dv01, "DV-02": self.check_dv02, "DV-03": self.check_dv03,
            "DV-04": self.check_dv04, "DV-05": self.check_dv05, "DV-06": self.check_dv06,
            "DV-07": self.check_dv07, "DV-08": self.check_dv08, "DV-09": self.check_dv09,
            "DV-10": self.check_dv10, "DV-11": self.check_dv11, "DV-12": self.check_dv12,
            "DV-13": self.check_dv13, "DV-14": self.check_dv14, "DV-15": self.check_dv15,
            "DV-16": self.check_dv16, "DV-17": self.check_dv17, "DV-18": self.check_dv18,
            "DV-19": self.check_dv19, "DV-20": self.check_dv20,
        }
        for entry in register["entries"]:
            entry_id = entry["id"]
            fn = checks.get(entry_id)
            if fn is None:
                self.record(entry_id, "UNVERIFIED", "register entry has no recompute in this pass")
            else:
                fn()
        convictions, findings = self.census()
        print("== Recompute pass (loop/derived-values.json) ==")
        for entry_id, verdict, detail in self.results:
            print(f"{entry_id} {verdict}: {detail}")
        print("== Duplication census ==")
        for line in findings:
            print(f"finding: {line}")
        for line in convictions:
            print(f"CONVICTION: {line}")
        bad = [r for r in self.results if r[1] in CONVICTING]
        print(f"== Summary: {len(self.results)} entries, {len(bad)} convictions, "
              f"{len(convictions)} census convictions, {len(findings)} census findings ==")
        return 1 if (bad or convictions) else 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--payload-dir", type=Path, default=DEFAULT_PAYLOAD_DIR)
    args = parser.parse_args()
    return Pass(args.root.resolve(), args.payload_dir).run()


if __name__ == "__main__":
    sys.exit(main())
