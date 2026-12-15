# -*- coding: utf-8 -*-
"""Report context, missing-data policy, and small value helpers."""
from __future__ import annotations

from copy import deepcopy
from pathlib import Path
from typing import Any

from .styles import MISSING

BLANK_STRINGS = {
    "",
    MISSING,
    "源数据不足",
    "「源数据不足」",
    "N/A",
    "n/a",
    "NA",
    "null",
    "None",
    "-",
    "—",
    "待填写",
    "（待填写）",
}


def is_blank(value: Any) -> bool:
    """True when a scalar should be rendered as 源数据不足.

    Zero and False are valid values and are not blank.
    """
    if value is None:
        return True
    if isinstance(value, str) and value.strip() in BLANK_STRINGS:
        return True
    return False


def cell_value(value: Any, default: str = MISSING) -> Any:
    return default if is_blank(value) else value


def has_rows(section: Any) -> bool:
    if not section:
        return False
    if isinstance(section, list):
        return len(section) > 0
    if isinstance(section, dict):
        rows = section.get("rows") or section.get("items") or section.get("data")
        return bool(rows)
    return False


def section_rows(section: Any) -> list:
    if section is None:
        return []
    if isinstance(section, list):
        return section
    if isinstance(section, dict):
        return list(section.get("rows") or section.get("items") or section.get("data") or [])
    return []


def section_status(section: Any, default: str = "missing") -> str:
    if isinstance(section, dict) and section.get("status"):
        return str(section["status"])
    if has_rows(section):
        return "filled"
    return default


def section_note(section: Any, key: str = "gap_reason") -> str:
    if isinstance(section, dict):
        return section.get(key) or section.get("notes") or section.get("source") or ""
    return ""


def row_get(row: Any, *keys, default=None):
    if isinstance(row, dict):
        for k in keys:
            if k in row and not is_blank(row[k]):
                return row[k]
        return default
    return default


def purchase_rate(search_vol, purchase_vol):
    """Derived 购买率 only when both volumes are present. Never invent."""
    if is_blank(search_vol) or is_blank(purchase_vol):
        return MISSING, "缺少月搜索量或月购买量，未测算"
    try:
        sv = float(str(search_vol).replace(",", "").replace(" ", ""))
        pv = float(str(purchase_vol).replace(",", "").replace(" ", ""))
    except (TypeError, ValueError):
        return MISSING, "搜索量或购买量无法数值化，未测算"
    if sv == 0:
        return MISSING, "月搜索量为 0，未测算购买率"
    return f"{pv / sv:.4%}", "测算（月购买量÷月搜索量），非源字段直接给出"


def status_fill(status: str) -> str:
    from . import styles as S
    st = (status or "").strip()
    if st in {"filled", "已填写"}:
        return S.GREEN_LT
    if st.startswith("可对照") or st in {"ok"}:
        return S.GREEN_LT
    if "部分" in st or st in {"partial"}:
        return S.YELLOW_LT
    return S.MISSING_FILL


def fill_status_label(status: str) -> str:
    mapping = {
        "filled": "已填写",
        "partial": "部分填写",
        "missing": "源数据不足",
    }
    return mapping.get(status, status or "源数据不足")


class ReportContext:
    def __init__(self, data: dict, assets_dir: Path | None = None):
        self.data = data if isinstance(data, dict) else {}
        self.meta = deepcopy(self.data.get("meta") or {})
        self.assets_dir = Path(assets_dir) if assets_dir else None
        self.statuses: list[dict] = []

    @property
    def product_zh(self) -> str:
        return self.meta.get("product_name_zh") or "（待填写品名）"

    @property
    def product_en(self) -> str:
        return self.meta.get("product_name_en") or ""

    @property
    def product_label(self) -> str:
        zh, en = self.product_zh, self.product_en
        if en and en not in zh:
            return f"{zh} / {en}"
        return zh

    @property
    def marketplace(self) -> str:
        return self.meta.get("marketplace") or "US"

    @property
    def report_date(self) -> str:
        return self.meta.get("report_date") or ""

    @property
    def timezone(self) -> str:
        return self.meta.get("timezone") or "Asia/Shanghai"

    @property
    def date_label(self) -> str:
        d = self.report_date or MISSING
        tz = self.timezone
        if d == MISSING:
            return d
        if tz and tz not in str(d):
            return f"{d}（{tz}）"
        return str(d)

    @property
    def report_id(self) -> str:
        return self.meta.get("report_id") or ""

    @property
    def keywords_text(self) -> str:
        kws = self.meta.get("keywords") or []
        if isinstance(kws, str):
            return kws
        if kws:
            return " / ".join(str(x) for x in kws)
        return MISSING

    @property
    def category_scope(self) -> str:
        return self.meta.get("category_scope") or ""

    @property
    def asins(self) -> list[str]:
        raw = self.meta.get("asins") or []
        if isinstance(raw, str):
            return [raw]
        return list(raw)

    @property
    def time_window(self) -> dict:
        return self.meta.get("time_window") or {}

    @property
    def complementary(self) -> dict:
        return self.meta.get("complementary") or {}

    @property
    def complementary_enabled(self) -> bool:
        c = self.complementary
        if not c:
            return False
        if c.get("enabled") is False:
            return False
        return bool(c.get("product_name_zh") or c.get("product_name_en") or c.get("enabled"))

    @property
    def complementary_label(self) -> str:
        c = self.complementary
        zh = c.get("product_name_zh") or "互补品类"
        en = c.get("product_name_en") or ""
        if en:
            return f"{zh} / {en}"
        return zh

    def complementary_banner_text(self, extra: str = "") -> str:
        base = f"【注意】以下为「{self.complementary_label}」数据，不得视为「{self.product_label}」数据。"
        return base + ((" " + extra) if extra else "")

    @property
    def sop_is_decision_gate(self) -> bool:
        return bool(self.meta.get("sop_is_decision_gate"))

    def sources_checked(self, extra: str = "") -> str:
        names = []
        for s in self.data.get("provenance") or self.meta.get("sources") or []:
            if isinstance(s, dict):
                n = s.get("name") or s.get("source_id") or s.get("source_type")
                if n:
                    names.append(str(n))
            elif s:
                names.append(str(s))
        text = "、".join(names) if names else "已提供的输入 JSON / 附件（如有）"
        if extra:
            text = text + "；" + extra
        return text

    def rec(self, sheet: str, section: str, status: str, sources: str = "", notes: str = ""):
        self.statuses.append({
            "sheet": sheet,
            "section": section,
            "status": status,
            "sources": sources,
            "notes": notes,
        })

    def get(self, *keys, default=None):
        cur: Any = self.data
        for k in keys:
            if not isinstance(cur, dict) or k not in cur:
                return default
            cur = cur[k]
        return cur

    def resolve_image(self, path_or_name: str | None) -> Path | None:
        if not path_or_name:
            return None
        p = Path(path_or_name)
        if p.exists():
            return p
        if self.assets_dir:
            cand = self.assets_dir / path_or_name
            if cand.exists():
                return cand
        return p
