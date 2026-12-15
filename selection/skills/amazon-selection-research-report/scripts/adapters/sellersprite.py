# -*- coding: utf-8 -*-
"""SellerSprite / 卖家精灵 official-export adapter.

No Cursor plugin was listed for SellerSprite as of 2026-12-04. This adapter
only ingests official Excel/CSV exports. It does not scrape unofficial APIs.
Column matching is conservative: known aliases are mapped; unknown layouts
return a structured gap instead of guessing numbers.
"""
from __future__ import annotations

from pathlib import Path
from typing import Any

from .base import AdapterResult, BaseAdapter

# Official export signatures (sheet titles / header aliases commonly seen
# on SellerSprite Excel exports). Matching is by header tokens, not filename.
KEYWORD_HEADER_ALIASES = {
    "keyword": ["关键词", "流量词", "搜索词", "Keyword", "Search Term"],
    "translation": ["中文", "翻译", "关键词翻译"],
    "monthly_search_volume": ["月搜索量", "搜索量", "Search Volume", "ABA搜索量"],
    "monthly_purchase_volume": ["月购买量", "购买量", "Purchase Volume"],
    "aba_rank": ["ABA排名", "ABA", "ABA Rank"],
    "spr": ["SPR", "所需广告位"],
    "relevance": ["相关度", "Relevance"],
    "purchase_rate_source": ["购买率", "Purchase Rate"],
}

LISTING_HEADER_ALIASES = {
    "asin": ["ASIN", "Asin"],
    "brand": ["品牌", "Brand"],
    "title": ["标题", "商品标题", "Title"],
    "price": ["价格", "Price", "售价"],
    "stars": ["评分", "星级", "Rating"],
    "reviews": ["评论数", "评分数", "Reviews"],
    "bsr": ["BSR", "大类BSR", "大类排名"],
    "monthly_units": ["月销量", "销量", "Monthly Sales"],
    "monthly_revenue": ["月销售额", "销售额"],
    "first_available": ["上架时间", "上架日期", "Available Date"],
    "seller": ["卖家", "Seller"],
    "seller_type": ["卖家类型", "FBA/FBM"],
}


def _norm(s: Any) -> str:
    return str(s or "").strip()


def _match_header(header: str, aliases: dict[str, list[str]]) -> str | None:
    h = _norm(header)
    if not h:
        return None
    for key, names in aliases.items():
        for name in names:
            if h == name or h.lower() == name.lower():
                return key
    return None


def _open_tables(path: Path) -> list[tuple[str, list[str], list[list]]]:
    suffix = path.suffix.lower()
    tables = []
    if suffix in {".xlsx", ".xlsm", ".xls"}:
        import openpyxl
        wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
        try:
            for name in wb.sheetnames:
                ws = wb[name]
                rows = []
                for rec in ws.iter_rows(values_only=True):
                    rows.append(list(rec))
                if not rows:
                    continue
                # find first non-empty row as header (skip banner rows with few cells)
                header_idx = 0
                for i, rec in enumerate(rows[:12]):
                    nonempty = [c for c in rec if c not in (None, "")]
                    if len(nonempty) >= 3:
                        header_idx = i
                        break
                headers = [_norm(c) for c in rows[header_idx]]
                body = [list(r) for r in rows[header_idx + 1 :] if any(x not in (None, "") for x in r)]
                tables.append((name, headers, body))
        finally:
            wb.close()
    elif suffix in {".csv", ".tsv"}:
        import csv
        delim = "\t" if suffix == ".tsv" else ","
        with path.open(encoding="utf-8-sig", newline="") as fh:
            reader = csv.reader(fh, delimiter=delim)
            rows = [list(r) for r in reader]
        if rows:
            headers = [_norm(c) for c in rows[0]]
            body = rows[1:]
            tables.append((path.stem, headers, body))
    return tables


def _map_rows(headers: list[str], body: list[list], aliases: dict[str, list[str]]) -> tuple[list[dict], int]:
    index = {}
    for i, h in enumerate(headers):
        key = _match_header(h, aliases)
        if key and key not in index:
            index[key] = i
    mapped = []
    for rec in body:
        item = {}
        for key, i in index.items():
            if i < len(rec) and rec[i] not in (None, ""):
                item[key] = rec[i]
        if item:
            mapped.append(item)
    return mapped, len(index)


class SellerSpriteAdapter(BaseAdapter):
    name = "sellersprite"
    source_type = "official-export:sellersprite"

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
                "sellersprite.export",
                "未附带卖家精灵官方导出。待 MCP 上线或用户提供官方 Excel/CSV 后再填③ / top200 / ④ / ⑤ / ① 等字段。",
                sheets=["①市场背景调查", "③站内竞争情况", "top200数据", "④top100打标数据", "⑤市场大盘分析"],
                expected="SellerSprite official Excel/CSV",
            ))
            return result

        any_mapped = False
        for path in files:
            try:
                tables = _open_tables(path)
            except Exception as exc:  # noqa: BLE001 — report as gap, do not invent
                result.gaps.append(self.gap(
                    f"sellersprite.parse:{path.name}",
                    f"无法读取导出文件：{exc}",
                    expected="SellerSprite official Excel/CSV",
                ))
                continue
            for sheet_name, headers, body in tables:
                kw_rows, kw_hits = _map_rows(headers, body, KEYWORD_HEADER_ALIASES)
                listing_rows, listing_hits = _map_rows(headers, body, LISTING_HEADER_ALIASES)
                # Prefer the mapping with more recognized columns; require >= 2 hits.
                if kw_hits >= 2 and kw_hits >= listing_hits and kw_rows:
                    for row in kw_rows:
                        row["source"] = f"卖家精灵官方导出:{path.name}/{sheet_name}"
                    result.data.setdefault("keywords", {}).setdefault("primary", {}).setdefault("rows", []).extend(kw_rows)
                    any_mapped = True
                    result.provenance.append(self.provenance(
                        source_id=f"sellersprite:{path.name}:{sheet_name}",
                        name=f"{path.name} / {sheet_name}",
                        used_for="③站内竞争情况",
                    ))
                elif listing_hits >= 2 and listing_rows:
                    for row in listing_rows:
                        row["source"] = f"卖家精灵官方导出:{path.name}/{sheet_name}"
                    result.data.setdefault("top200", {}).setdefault("rows", []).extend(listing_rows)
                    # Also seed top100 with the same rows if ASIN present (tag columns stay missing).
                    tagged = []
                    for row in listing_rows:
                        tagged.append({k: row[k] for k in row})
                    result.data.setdefault("top100_tags", {}).setdefault("rows", []).extend(tagged)
                    any_mapped = True
                    result.provenance.append(self.provenance(
                        source_id=f"sellersprite:{path.name}:{sheet_name}",
                        name=f"{path.name} / {sheet_name}",
                        used_for="top200数据 / ④top100打标数据（仅已识别列）",
                    ))
                else:
                    result.warnings.append(
                        f"{path.name}/{sheet_name} 未识别为关键词表或 listing 表（已识别列不足），已跳过，未猜测数字。"
                    )
        if not any_mapped:
            result.gaps.append(self.gap(
                "sellersprite.signature",
                "已提供文件，但表头无法与卖家精灵关键词/listing 官方导出签名对齐。请核对是否为官方导出，或在 references/mcp-adapters.md 扩展签名。",
                expected="SellerSprite official Excel/CSV",
            ))
        return result
