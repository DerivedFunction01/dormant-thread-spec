#!/usr/bin/env python3
"""Tasks index and Gemini export builder.

Reads the canonical task files at tasks/*/TASK.md in their fixed field
form (description line at the head; labeled Status, Trigger, Inputs, and
Outputs lines; the on-trigger body under its own heading) and writes:

- exports/tasks-index.json: the generated index, one entry per task
  folder carrying the folder name, the description lifted verbatim from
  the TASK.md head, its status, and a SHA-256 hash of the on-trigger
  body computed here. The hash lives only in this generated index.
- bindings/gemini/export.json: the Gemini-side export, one entry per
  schedule in bindings/gemini/schedule-config.json joined to its
  canonical task by folder name, carrying the canonical body and the
  binding's schedule fields.

Both outputs stand in the printed JSON form (indent 2).
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

VERSION = "1.0.0"

ROOT = Path(__file__).resolve().parents[1]
TASKS_DIR = ROOT / "tasks"
INDEX_PATH = ROOT / "exports" / "tasks-index.json"
CONFIG_PATH = ROOT / "bindings" / "gemini" / "schedule-config.json"
EXPORT_PATH = ROOT / "bindings" / "gemini" / "export.json"

FIELDS = ("Status", "Trigger", "Inputs", "Outputs")
BODY_HEADING = "## On-trigger body"


def parse_task(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    description = next(line.strip() for line in lines if line.strip())
    fields: dict[str, str] = {}
    for line in lines:
        for field in FIELDS:
            prefix = f"{field}: "
            if line.startswith(prefix):
                fields[field.lower()] = line[len(prefix):].strip()
    if BODY_HEADING not in text:
        raise ValueError(f"{path}: missing '{BODY_HEADING}' heading")
    body = text.split(BODY_HEADING, 1)[1].strip()
    missing = [f for f in ("status", "trigger", "inputs", "outputs") if f not in fields]
    if missing:
        raise ValueError(f"{path}: missing labeled lines: {', '.join(missing)}")
    return {
        "folder": path.parent.name,
        "description": description,
        "status": fields["status"],
        "trigger": fields["trigger"],
        "inputs": fields["inputs"],
        "outputs": fields["outputs"],
        "body": body,
        "sha256": hashlib.sha256(body.encode("utf-8")).hexdigest(),
    }


def load_tasks() -> list[dict]:
    return [parse_task(p) for p in sorted(TASKS_DIR.glob("*/TASK.md"))]


def write_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def main() -> int:
    tasks = load_tasks()
    index = {
        "generated_by": "tools/tasks_index.py",
        "tasks": [
            {
                "folder": t["folder"],
                "description": t["description"],
                "status": t["status"],
                "sha256": t["sha256"],
            }
            for t in tasks
        ],
    }
    write_json(INDEX_PATH, index)

    config = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    by_folder = {t["folder"]: t for t in tasks}
    export_entries = []
    for schedule in config.get("schedules", []):
        task = by_folder[schedule["task_folder"]]
        export_entries.append({
            "task_folder": task["folder"],
            "description": task["description"],
            "status": task["status"],
            "trigger": task["trigger"],
            "inputs": task["inputs"],
            "outputs": task["outputs"],
            "body": task["body"],
            "schedule_id": schedule["schedule_id"],
            "payload_role": schedule["payload_role"],
            "cadence": schedule["cadence"],
            "bootstrap_prompt": schedule["bootstrap_prompt"],
            "channel": schedule["channel"],
            "channel_conversation_id": schedule["channel_conversation_id"],
            "schedule_status": schedule["status"],
        })
    export = {
        "generated_by": "tools/tasks_index.py",
        "harness": config.get("harness", "gemini"),
        "schedules": export_entries,
        "inactive_inventory": config.get("inactive_inventory", []),
    }
    write_json(EXPORT_PATH, export)
    print(f"indexed {len(tasks)} tasks; exported {len(export_entries)} schedules")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
