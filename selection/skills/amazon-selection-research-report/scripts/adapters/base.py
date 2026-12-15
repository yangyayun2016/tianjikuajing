# -*- coding: utf-8 -*-
"""Adapter contracts. No secrets. No unofficial scrapers."""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable


@dataclass
class Gap:
    field: str
    reason: str
    expected_source: str = ""
    sheets: list[str] = field(default_factory=list)

    def as_dict(self) -> dict:
        return {
            "field": self.field,
            "reason": self.reason,
            "expected_source": self.expected_source,
            "sheets": list(self.sheets),
        }


@dataclass
class AdapterResult:
    """Partial input-JSON fragments plus structured gaps and provenance."""
    adapter: str
    data: dict = field(default_factory=dict)
    gaps: list[Gap] = field(default_factory=list)
    provenance: list[dict] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    def as_dict(self) -> dict:
        return {
            "adapter": self.adapter,
            "data": self.data,
            "gaps": [g.as_dict() if isinstance(g, Gap) else g for g in self.gaps],
            "provenance": self.provenance,
            "warnings": self.warnings,
        }


def deep_merge(base: dict, extra: dict) -> dict:
    """Merge extra into base. Lists are concatenated. Scalars from extra win
    only when they are not None. Never fills missing with 0.
    """
    out = dict(base)
    for key, value in (extra or {}).items():
        if key not in out or out[key] is None:
            out[key] = value
            continue
        if isinstance(out[key], dict) and isinstance(value, dict):
            out[key] = deep_merge(out[key], value)
        elif isinstance(out[key], list) and isinstance(value, list):
            out[key] = list(out[key]) + list(value)
        elif value is not None:
            out[key] = value
    return out


def merge_fragments(*results: AdapterResult | dict) -> dict:
    acc: dict = {}
    provenances: list = []
    gaps: list = []
    for item in results:
        if isinstance(item, AdapterResult):
            acc = deep_merge(acc, item.data or {})
            provenances.extend(item.provenance or [])
            gaps.extend(g.as_dict() if isinstance(g, Gap) else g for g in item.gaps)
        elif isinstance(item, dict):
            # allow raw fragments or AdapterResult.as_dict()
            data = item.get("data") if "adapter" in item and "data" in item else item
            acc = deep_merge(acc, data or {})
            provenances.extend(item.get("provenance") or [])
            gaps.extend(item.get("gaps") or [])
    if provenances:
        acc.setdefault("provenance", [])
        acc["provenance"] = list(acc["provenance"]) + provenances
    if gaps:
        acc.setdefault("adapter_gaps", [])
        acc["adapter_gaps"] = list(acc.get("adapter_gaps") or []) + gaps
    return acc


class BaseAdapter:
    name = "base"
    source_type = "unknown"

    def ingest(self, context: dict) -> AdapterResult:
        """context may include file paths, raw MCP payloads, meta."""
        raise NotImplementedError

    def gap(self, field: str, reason: str, sheets: Iterable[str] = (), expected: str = "") -> Gap:
        return Gap(field=field, reason=reason, expected_source=expected or self.name, sheets=list(sheets))

    def provenance(self, *, source_id: str, name: str, used_for: str, retrieved_at: str = "", notes: str = "") -> dict:
        return {
            "source_id": source_id,
            "source_type": self.source_type,
            "name": name,
            "used_for": used_for,
            "retrieved_at": retrieved_at or "",
            "notes": notes,
        }

    @staticmethod
    def first_existing(paths: Iterable[str | Path] | None) -> list[Path]:
        found = []
        for p in paths or []:
            path = Path(p)
            if path.exists() and path.is_file():
                found.append(path)
        return found


# Environment variable *names* only (never values / secrets).
ENV_VAR_NAMES = {
    "user-sif": {
        "optional": [
            "SIF_MCP_ENDPOINT",
            "SIF_COUNTRY_DEFAULT",
        ],
        "notes": (
            "Prefer the already-connected private MCP namespace user-sif. "
            "Do not store tokens or cookies in the skill or in input JSON. "
            "Daily data preference: private user-sif first; rarely use public MyLevis Hub SIF."
        ),
    },
    "sellersprite": {
        "optional": [
            "SELLERSPRITE_EXPORT_DIR",
        ],
        "notes": (
            "No Cursor plugin for SellerSprite/卖家精灵 was listed as of 2026-12-04. "
            "Ingest official Excel/CSV exports until an MCP exists. Do not scrape unofficial APIs."
        ),
    },
    "sorftime": {
        "optional": [
            "SORFTIME_EXPORT_DIR",
        ],
        "notes": "No Cursor plugin for Sorftime as of 2026-12-04. Official exports only.",
    },
    "google_trends": {
        "optional": [
            "GOOGLE_TRENDS_EXPORT_DIR",
        ],
        "notes": (
            "Use official Google Trends CSV. Do not default to unofficial scrapers (including pytrends). "
            "A future MCP can implement the same adapter interface."
        ),
    },
    "patsnap": {
        "optional": [
            "PATSNAP_EXPORT_DIR",
        ],
        "notes": (
            "No Cursor plugin for PatSnap/智慧芽 as of 2026-12-04. "
            "Ingest official patent reports until an MCP exists."
        ),
    },
}
