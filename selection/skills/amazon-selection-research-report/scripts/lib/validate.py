# -*- coding: utf-8 -*-
"""Lightweight validation of the report input JSON against schema.json.

Fails closed on structural errors. Missing optional sheet data is allowed
(the builder will mark 「源数据不足」).
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

SCHEMA_FILENAME = "schema.json"

REQUIRED_META = ["product_name_zh", "marketplace", "report_date"]

META_TYPES = {
    "product_name_zh": str,
    "product_name_en": str,
    "marketplace": str,
    "report_date": str,
    "timezone": str,
    "report_id": str,
    "category_scope": str,
    "keywords": (list, str),
    "asins": (list, str),
    "time_window": dict,
    "complementary": dict,
    "sop_is_decision_gate": bool,
    "sources": list,
    "example": bool,
    "example_disclaimer": str,
}


class ValidationError(ValueError):
    def __init__(self, errors: list[str]):
        self.errors = errors
        super().__init__("输入 JSON 校验失败：\n- " + "\n- ".join(errors))


def load_schema(schema_path: Path | None = None) -> dict:
    if schema_path is None:
        schema_path = Path(__file__).resolve().parent.parent / SCHEMA_FILENAME
    return json.loads(Path(schema_path).read_text(encoding="utf-8"))


def _type_ok(value, expected) -> bool:
    if expected is Any:
        return True
    if isinstance(expected, tuple):
        return isinstance(value, expected)
    return isinstance(value, expected)


def validate_input(data: Any, schema: dict | None = None) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["根节点必须是 JSON object"]

    meta = data.get("meta")
    if not isinstance(meta, dict):
        errors.append("缺少必填对象 meta")
        return errors

    for key in REQUIRED_META:
        if key not in meta or meta[key] in (None, ""):
            errors.append(f"meta.{key} 为必填且不能为空")

    for key, typ in META_TYPES.items():
        if key in meta and meta[key] is not None and not _type_ok(meta[key], typ):
            errors.append(f"meta.{key} 类型不正确（期望 {typ}）")

    if "marketplace" in meta and isinstance(meta["marketplace"], str):
        if not meta["marketplace"].strip():
            errors.append("meta.marketplace 不能为空白")

    tw = meta.get("time_window")
    if tw is not None and not isinstance(tw, dict):
        errors.append("meta.time_window 必须是对象")

    comp = meta.get("complementary")
    if comp is not None and not isinstance(comp, dict):
        errors.append("meta.complementary 必须是对象")

    # Sheet blocks, if present, must be objects or lists — never scalars that
    # would be mistaken for invented aggregates.
    known_sheet_keys = {
        "cover", "toc", "market_background", "google_trends", "keywords",
        "top200", "top100_tags", "market_dashboard", "competitors", "qa_rv",
        "profit", "roi", "suppliers", "spec", "approval", "launch", "compliance",
        "product_types", "params", "price_1688", "opportunities", "compare",
        "sop_gates", "checklist", "voc_def", "complementary_archive",
        "provenance", "attachments", "meta",
    }
    for key, value in data.items():
        if key not in known_sheet_keys:
            # Extension point: unknown top-level keys are allowed if they are
            # objects, so new adapters can land data without breaking the build.
            if value is not None and not isinstance(value, (dict, list, str, int, float, bool)):
                errors.append(f"未知字段 {key} 的类型不受支持")
            continue
        if key in {"provenance", "attachments"} and value is not None and not isinstance(value, list):
            errors.append(f"{key} 必须是数组")
        elif key not in {"meta", "provenance", "attachments"} and value is not None and not isinstance(value, (dict, list)):
            errors.append(f"章节 {key} 必须是对象或数组")

    if schema:
        schema_required = ((schema.get("properties") or {}).get("meta") or {}).get("required") or REQUIRED_META
        for key in schema_required:
            if key not in meta or meta[key] in (None, ""):
                msg = f"meta.{key} 为 schema 必填"
                if msg not in errors:
                    errors.append(msg)

    return errors


def validate_or_raise(data: Any, schema_path: Path | None = None) -> dict:
    schema = None
    if schema_path or True:
        try:
            schema = load_schema(schema_path)
        except FileNotFoundError:
            schema = None
    errors = validate_input(data, schema)
    if errors:
        raise ValidationError(errors)
    return data
