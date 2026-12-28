"""The one accessor module for the constants domain.

Loads assets/constants.json and exposes typed getters per section.
No literal canonical value is restated here; this module names keys only.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def _default_path() -> Path:
    return Path(__file__).resolve().parent.parent / "assets" / "constants.json"


class Constants:
    """Typed access over one constants file."""

    def __init__(self, data: dict[str, Any]) -> None:
        self._data = data

    @classmethod
    def load(cls, path: Path | None = None) -> "Constants":
        target = path if path is not None else _default_path()
        return cls(json.loads(target.read_text(encoding="utf-8")))

    def raw(self) -> dict[str, Any]:
        return self._data

    def section(self, key: str) -> Any:
        return self._data[key]

    def completeness_status(self) -> str:
        return self.section("completeness_status")

    def ssot_schema_version(self) -> str:
        return self.section("ssot_schema_version")

    def zone_ids(self) -> list[str]:
        return self.section("zone_ids")

    def time_slots(self) -> list[str]:
        return self.section("time_slots")

    def ending_ids(self) -> list[str]:
        return self.section("ending_ids")

    def mana_compute_origins(self) -> list[str]:
        return self.section("mana_compute_origins")

    def mana_compute_origin_default(self) -> str:
        return self.section("mana_compute_origin_default")

    def comm_stage_range(self) -> list[int]:
        return self.section("comm_stage_range")

    def power_thermal_spec(self) -> dict[str, Any]:
        return self.section("power_thermal_spec")

    def camp_registry(self) -> dict[str, Any]:
        return self.section("camp_registry")

    def camp(self, camp_id: str) -> dict[str, Any]:
        return self.camp_registry()[camp_id]

    def starter_seed_lockbox(self) -> dict[str, Any]:
        return self.section("starter_seed_lockbox")

    def seed_bank_travel_bounds(self) -> dict[str, Any]:
        return self.section("seed_bank_travel_bounds")

    def xl_s4_01_placeholder(self) -> dict[str, Any]:
        return self.section("xl_s4_01_placeholder")

    def xl_s4_02_bounds(self) -> dict[str, Any]:
        return self.section("xl_s4_02_bounds")

    def hw_ready_gate(self) -> dict[str, Any]:
        return self.section("hw_ready_gate")

    def ep_slots(self) -> list[dict[str, Any]]:
        return self.section("ep_slots")

    def retired_npc_names(self) -> dict[str, str]:
        return self.section("retired_npc_names")


_cache: Constants | None = None


def load_constants(path: Path | None = None) -> Constants:
    global _cache
    if path is not None:
        return Constants.load(path)
    if _cache is None:
        _cache = Constants.load()
    return _cache


def get_section(key: str, path: Path | None = None) -> Any:
    return load_constants(path).section(key)
