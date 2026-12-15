# -*- coding: utf-8 -*-
from __future__ import annotations

import json
import sys
from pathlib import Path

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

CANONICAL = [
    "项目封面",
    "目录与数据说明",
    "①市场背景调查",
    "②谷歌趋势",
    "③站内竞争情况",
    "top200数据",
    "④top100打标数据",
    "⑤市场大盘分析",
    "⑥竞品分析",
    "⑦QA&RV分析",
    "⑧单品利润测算",
    "⑨项目ROI核算",
    "⑩供应商初步审查表",
    "⑪产品规格书",
    "⑫产品立项表",
    "⑬产品上市时间",
    "⑭合规排查（专利检索）",
    "⑮产品类型拆解",
    "⑯参数配置调研",
    "⑰价格与1688供货",
    "⑱机会点与空白市场",
    "⑲互补维度对照表",
    "⑳SOP选品门禁",
    "㉑立项检查清单",
    "㉒产品定义与VOC",
]


def load_json(path: Path) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def cell_values(ws):
    vals = []
    for row in ws.iter_rows(values_only=True):
        for v in row:
            if v is not None and v != "":
                vals.append(v)
    return vals


def workbook_text(path: Path) -> str:
    wb = load_workbook(path, data_only=False, read_only=True)
    try:
        parts = []
        for name in wb.sheetnames:
            ws = wb[name]
            for v in cell_values(ws):
                parts.append(str(v))
        return "\n".join(parts)
    finally:
        wb.close()


def assert_26_sheets(wb_or_names, complementary_name: str | None = None):
    names = list(wb_or_names.sheetnames) if hasattr(wb_or_names, "sheetnames") else list(wb_or_names)
    assert len(names) == 26, f"expected 26 sheets, got {len(names)}: {names}"
    for expected in CANONICAL:
        assert expected in names, f"missing sheet {expected}"
    archive = [n for n in names if n.startswith("㉓")]
    assert len(archive) == 1, f"expected one ㉓ sheet, got {archive}"
    if complementary_name:
        assert complementary_name in archive[0]
