#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build a 26-sheet 综合维度市场调研 Excel workbook from a normalized JSON input.

Usage:
  python scripts/build_report.py --input path/to/input.json --output path/to/report.xlsx
  python scripts/build_report.py --template-only --output templates/综合维度市场调研报告-模板.xlsx

The builder fails closed on schema errors. Missing optional fields are written
as 「源数据不足」 and are never invented as 0 or as another product's numbers.
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path

from openpyxl import Workbook

# Allow running from the scripts/ directory or from the skill root.
SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from lib.context import ReportContext  # noqa: E402
from lib.defaults import SHEET_SPECS  # noqa: E402
from lib.sheets import CORE_BUILDERS, expected_sheet_names, sheet_toc  # noqa: E402
from lib.styles import MISSING  # noqa: E402
from lib.validate import ValidationError, validate_or_raise  # noqa: E402

BLANK_META = {
    "product_name_zh": "（待填写品名）",
    "product_name_en": "",
    "marketplace": "US",
    "report_date": "",
    "timezone": "Asia/Shanghai",
    "report_id": "",
    "category_scope": "",
    "keywords": [],
    "asins": [],
    "sop_is_decision_gate": False,
}


def blank_input() -> dict:
    return {
        "meta": dict(BLANK_META),
        "provenance": [],
    }


def load_input(path: Path) -> dict:
    raw = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        raise ValidationError(["根节点必须是 JSON object"])
    return raw


def build_workbook(data: dict, assets_dir: Path | None = None, schema_path: Path | None = None) -> tuple[Workbook, ReportContext]:
    validate_or_raise(data, schema_path=schema_path)
    ctx = ReportContext(data, assets_dir=assets_dir)
    names = expected_sheet_names(ctx)

    wb = Workbook()
    default = wb.active
    wb.remove(default)

    # Build content sheets first so TOC can read ctx.statuses, then insert TOC
    # at position 2 and cover stays first.
    cover_fn = dict(CORE_BUILDERS)["cover"]
    cover_fn(wb, ctx)
    for key, fn in CORE_BUILDERS:
        if key == "cover":
            continue
        fn(wb, ctx)

    sheet_toc(wb, ctx, names)

    # Reorder to the canonical 26-sheet sequence.
    order = ["项目封面", "目录与数据说明"]
    for spec in SHEET_SPECS:
        if spec["key"] in {"cover", "toc"}:
            continue
        order.append(names[spec["key"]])
    # Safety: any unexpected sheet goes to the end (should not happen).
    existing = list(wb.sheetnames)
    final = [n for n in order if n in existing]
    for n in existing:
        if n not in final:
            final.append(n)
    for i, name in enumerate(final):
        current = wb.sheetnames.index(name)
        if current != i:
            wb.move_sheet(name, offset=i - current)

    product = ctx.product_label
    wb.properties.title = f"{ctx.product_zh}综合维度市场调研报告"
    wb.properties.creator = "amazon-selection-research-report"
    wb.properties.description = (
        f"{product} comprehensive selection research workbook. "
        f"Date {ctx.date_label}. Built from normalized JSON only; missing fields marked {MISSING}."
    )
    return wb, ctx


def write_workbook(wb: Workbook, output: Path) -> Path:
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    wb.save(output)
    return output


def parse_args(argv=None):
    p = argparse.ArgumentParser(description="Build the 26-sheet Amazon selection research workbook.")
    p.add_argument("--input", "-i", help="Path to normalized input JSON.")
    p.add_argument("--output", "-o", required=True, help="Output .xlsx path.")
    p.add_argument("--schema", help="Path to schema.json (defaults to scripts/schema.json).")
    p.add_argument("--assets-dir", help="Directory used to resolve relative image paths.")
    p.add_argument("--template-only", action="store_true",
                   help="Build an empty structural template (all data cells 「源数据不足」).")
    p.add_argument("--print-status", action="store_true", help="Print per-section fill status to stdout.")
    return p.parse_args(argv)


def main(argv=None) -> int:
    args = parse_args(argv)
    schema_path = Path(args.schema) if args.schema else (SCRIPTS_DIR / "schema.json")
    assets_dir = Path(args.assets_dir) if args.assets_dir else None

    if args.template_only:
        data = blank_input()
        # template-only is allowed to have an empty report_date; fill a
        # placeholder that is not a fabricated market number.
        data["meta"]["report_date"] = data["meta"]["report_date"] or "（待填写）"
        data["meta"]["product_name_zh"] = data["meta"]["product_name_zh"] or "（待填写品名）"
    else:
        if not args.input:
            print("error: --input is required unless --template-only is set", file=sys.stderr)
            return 2
        data = load_input(Path(args.input))

    try:
        wb, ctx = build_workbook(data, assets_dir=assets_dir, schema_path=schema_path)
    except ValidationError as exc:
        print(str(exc), file=sys.stderr)
        return 2

    out = write_workbook(wb, Path(args.output))
    print(f"saved {out} sheets {len(wb.sheetnames)}")
    for i, name in enumerate(wb.sheetnames, 1):
        print(f"  {i:02d}. {name}")
    if args.print_status:
        for rec in ctx.statuses:
            print(f"  [{rec['status']}] {rec['sheet']} / {rec['section']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
