# -*- coding: utf-8 -*-
"""PatSnap / 智慧芽 official-report adapter.

No Cursor plugin was listed for PatSnap/智慧芽 as of 2026-12-04. Official
Excel/CSV/PDF-extracted tables only. Conservative header matching.
"""
from __future__ import annotations

from pathlib import Path

from .base import AdapterResult, BaseAdapter
from .sellersprite import _map_rows, _open_tables

PATENT_ALIASES = {
    "patent_no": ["专利号", "公开号", "Publication Number", "Patent Number", "公开（公告）号", "申请号"],
    "title": ["标题", "发明名称", "Title", "专利名称"],
    "applicant": ["申请人", "专利权人", "Assignee", "Applicant", "当前权利人"],
    "legal_status": ["法律状态", "Legal Status", "法律状态（有效）"],
    "notes": ["摘要", "Abstract", "备注", "说明"],
}


class PatSnapAdapter(BaseAdapter):
    name = "patsnap"
    source_type = "official-export:patsnap"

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
                "patsnap.export",
                "未附带 PatSnap / 智慧芽官方检索报告。⑭ 专利检索栏保持「源数据不足」，不得编造检索结果。",
                sheets=["⑭合规排查（专利检索）"],
                expected="PatSnap / 智慧芽 official report (Excel/CSV)",
            ))
            return result

        any_mapped = False
        for path in files:
            try:
                tables = _open_tables(path)
            except Exception as exc:  # noqa: BLE001
                result.gaps.append(self.gap(f"patsnap.parse:{path.name}", f"无法读取报告：{exc}"))
                continue
            for sheet_name, headers, body in tables:
                rows, hits = _map_rows(headers, body, PATENT_ALIASES)
                if hits >= 2 and rows:
                    for row in rows:
                        row["source"] = f"PatSnap/智慧芽官方报告:{path.name}/{sheet_name}"
                    result.data.setdefault("compliance", {}).setdefault("patents", {}).setdefault("rows", []).extend(rows)
                    any_mapped = True
                    result.provenance.append(self.provenance(
                        source_id=f"patsnap:{path.name}:{sheet_name}",
                        name=f"{path.name} / {sheet_name}",
                        used_for="⑭合规排查（专利检索）",
                    ))
                else:
                    result.warnings.append(f"{path.name}/{sheet_name} 未识别为专利检索表，已跳过。")
        if not any_mapped:
            result.gaps.append(self.gap(
                "patsnap.signature",
                "已提供文件，但表头无法与专利号/标题/申请人对齐。未编造检索结果。",
                sheets=["⑭合规排查（专利检索）"],
                expected="PatSnap / 智慧芽 official report",
            ))
        return result
