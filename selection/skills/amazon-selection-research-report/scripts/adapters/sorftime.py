# -*- coding: utf-8 -*-
"""Sorftime official-export adapter.

No Cursor plugin was listed for Sorftime as of 2026-12-04. Official Excel/CSV
exports only. Conservative header matching; unknown layouts return a gap.
"""
from __future__ import annotations

from pathlib import Path

from .base import AdapterResult, BaseAdapter
from .sellersprite import LISTING_HEADER_ALIASES, _map_rows, _open_tables, _norm

DASHBOARD_ALIASES = {
    "indicator": ["指标", "Metric", "名称", "维度"],
    "scope": ["口径", "统计口径", "范围", "Scope"],
    "value": ["数值", "Value", "数量", "占比"],
    "unit": ["单位", "Unit"],
    "notes": ["说明", "备注", "原文"],
}


class SorftimeAdapter(BaseAdapter):
    name = "sorftime"
    source_type = "official-export:sorftime"

    def ingest(self, context: dict) -> AdapterResult:
        result = AdapterResult(adapter=self.name)
        files = self.first_existing(context.get("files") or [])
        export_dir = context.get("export_dir")
        if export_dir:
            p = Path(export_dir)
            if p.is_dir():
                files.extend(sorted(x for x in p.iterdir() if x.suffix.lower() in {".xlsx", ".xlsm", ".xls", ".csv", ".tsv"}))
        if not files:
            result.gaps.append(self.gap(
                "sorftime.export",
                "未附带 Sorftime 官方导出。待 MCP 上线或用户提供官方 Excel/CSV 后再填⑤ / ⑥ / 机会点等字段。",
                sheets=["⑤市场大盘分析", "⑥竞品分析", "⑱机会点与空白市场"],
                expected="Sorftime official Excel/CSV",
            ))
            return result

        any_mapped = False
        for path in files:
            try:
                tables = _open_tables(path)
            except Exception as exc:  # noqa: BLE001
                result.gaps.append(self.gap(f"sorftime.parse:{path.name}", f"无法读取导出文件：{exc}"))
                continue
            for sheet_name, headers, body in tables:
                dash_rows, dash_hits = _map_rows(headers, body, DASHBOARD_ALIASES)
                listing_rows, listing_hits = _map_rows(headers, body, LISTING_HEADER_ALIASES)
                if dash_hits >= 2 and dash_hits >= listing_hits and dash_rows:
                    for row in dash_rows:
                        row["source"] = f"Sorftime官方导出:{path.name}/{sheet_name}"
                    result.data.setdefault("market_dashboard", {}).setdefault("metrics", {}).setdefault("rows", []).extend(dash_rows)
                    any_mapped = True
                    result.provenance.append(self.provenance(
                        source_id=f"sorftime:{path.name}:{sheet_name}",
                        name=f"{path.name} / {sheet_name}",
                        used_for="⑤市场大盘分析",
                    ))
                elif listing_hits >= 2 and listing_rows:
                    for row in listing_rows:
                        row["source"] = f"Sorftime官方导出:{path.name}/{sheet_name}"
                    result.data.setdefault("competitors", {}).setdefault("asin_matrix", {}).setdefault("rows", []).extend(listing_rows)
                    result.data.setdefault("top200", {}).setdefault("rows", []).extend(listing_rows)
                    any_mapped = True
                    result.provenance.append(self.provenance(
                        source_id=f"sorftime:{path.name}:{sheet_name}",
                        name=f"{path.name} / {sheet_name}",
                        used_for="⑥竞品分析 / top200数据",
                    ))
                else:
                    result.warnings.append(f"{path.name}/{sheet_name} 未识别为 Sorftime 大盘或竞品表，已跳过。")
        if not any_mapped:
            result.gaps.append(self.gap(
                "sorftime.signature",
                "已提供文件，但表头无法与 Sorftime 官方导出签名对齐。未猜测数字。",
                expected="Sorftime official Excel/CSV",
            ))
        return result
