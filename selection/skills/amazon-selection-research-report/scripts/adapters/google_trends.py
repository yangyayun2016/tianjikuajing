# -*- coding: utf-8 -*-
"""Official Google Trends CSV adapter.

Interest is a relative 0–100 index. Series are not comparable to each other
or to ABA search volume. Do not default to unofficial scrapers (pytrends).
A future Trends MCP should implement the same ingest() contract.
"""
from __future__ import annotations

import csv
from pathlib import Path

from .base import AdapterResult, BaseAdapter


def _is_official_trends_csv(path: Path) -> tuple[bool, str]:
    try:
        text = path.read_text(encoding="utf-8-sig", errors="replace")
    except OSError as exc:
        return False, str(exc)
    head = "\n".join(text.splitlines()[:8])
    markers = ("Interest over time", "Interest by region", "Interest by subregion",
               "Interest by metro", "Related queries", "Related topics",
               "时间范围内的兴趣趋势", "感兴趣的地区", "相关查询")
    if any(m in head for m in markers) or "Category:" in head or "类别:" in head:
        return True, head
    # Some official files start directly with Week/Day/Month + term columns
    # after a blank line following a Category header further down — still accept
    # if the first data header looks like a Trends time-series.
    for line in text.splitlines()[:20]:
        low = line.lower()
        if low.startswith("week,") or low.startswith("month,") or low.startswith("day,") \
           or line.startswith("周,") or line.startswith("月,") or line.startswith("天,"):
            return True, head
    return False, "未发现 Google Trends 官方 CSV 签名（Interest over time / Category / Week 等）"


def _parse_interest_over_time(path: Path) -> list[dict]:
    lines = path.read_text(encoding="utf-8-sig", errors="replace").splitlines()
    # Official files often contain several sections separated by blank lines.
    sections: list[list[str]] = []
    cur: list[str] = []
    for line in lines:
        if not line.strip():
            if cur:
                sections.append(cur)
                cur = []
            continue
        cur.append(line)
    if cur:
        sections.append(cur)

    rows = []
    for sec in sections:
        title = sec[0]
        # find header row: first line with a comma and a time-like first cell
        header_idx = None
        for i, line in enumerate(sec):
            if "," in line:
                first = line.split(",", 1)[0].strip().strip('"')
                if first.lower() in {"week", "month", "day", "time", "周", "月", "天", "日期"} or i >= 0:
                    # Prefer explicit time header; otherwise skip title-only lines
                    if first.lower() in {"week", "month", "day", "time", "周", "月", "天", "日期"} or first.endswith(":") is False:
                        if first not in {"Category", "类别", "Interest over time", "时间范围内的兴趣趋势"}:
                            header_idx = i
                            break
        if header_idx is None:
            continue
        reader = csv.reader(sec[header_idx:])
        try:
            headers = next(reader)
        except StopIteration:
            continue
        if not headers:
            continue
        time_col = headers[0]
        terms = [h for h in headers[1:] if h]
        if not terms:
            continue
        # Only treat as interest-over-time if the first column looks temporal
        # or the section title mentions interest over time.
        temporal = time_col.lower() in {"week", "month", "day", "time", "周", "月", "天", "日期"} \
            or "interest over time" in title.lower() or "兴趣趋势" in title
        if not temporal:
            continue
        series_notes = []
        last_values = {}
        n_points = 0
        for rec in reader:
            if not rec or rec[0] in (None, ""):
                continue
            n_points += 1
            for i, term in enumerate(terms, 1):
                if i < len(rec) and rec[i] not in (None, "", "<1"):
                    last_values[term] = rec[i]
        for term in terms:
            if term in last_values:
                rows.append({
                    "point": f"{term} 相对兴趣（官方指数，最后一期非空值）",
                    "text": last_values[term],
                    "terms": term,
                    "source": f"Google Trends 官方 CSV:{path.name}",
                    "notes": f"序列共识别 {n_points} 期；指数为 0–100 相对值，不可与 ABA 搜索量或其他词序列直接比较。缺失期未补 0。",
                })
            else:
                rows.append({
                    "point": f"{term} 相对兴趣",
                    "text": None,  # builder will mark 源数据不足
                    "terms": term,
                    "source": f"Google Trends 官方 CSV:{path.name}",
                    "notes": "官方文件中该词没有可解析的数值（可能整段为空或仅为 <1）。未写成 0。",
                })
        if rows:
            series_notes.append(title)
    return rows


class GoogleTrendsAdapter(BaseAdapter):
    name = "google_trends"
    source_type = "official-export:google-trends"

    def ingest(self, context: dict) -> AdapterResult:
        result = AdapterResult(adapter=self.name)
        files = self.first_existing(context.get("files") or [])
        export_dir = context.get("export_dir")
        if export_dir:
            p = Path(export_dir)
            if p.is_dir():
                files.extend(sorted(x for x in p.iterdir() if x.suffix.lower() in {".csv", ".tsv"}))
        if not files:
            result.gaps.append(self.gap(
                "google_trends.csv",
                "未附带官方 Google Trends CSV。不要使用非官方抓取作为默认来源。未来 MCP 可实现同一 ingest() 接口。",
                sheets=["②谷歌趋势"],
                expected="Google Trends official CSV",
            ))
            return result

        any_ok = False
        for path in files:
            ok, reason = _is_official_trends_csv(path)
            if not ok:
                result.gaps.append(self.gap(
                    f"google_trends.signature:{path.name}",
                    reason,
                    sheets=["②谷歌趋势"],
                    expected="Google Trends official CSV",
                ))
                continue
            points = _parse_interest_over_time(path)
            if not points:
                result.gaps.append(self.gap(
                    f"google_trends.parse:{path.name}",
                    "文件通过签名检查，但未能解析出兴趣趋势数据。未编造指数。",
                    sheets=["②谷歌趋势"],
                    expected="Google Trends official CSV",
                ))
                continue
            any_ok = True
            result.data.setdefault("google_trends", {}).setdefault("seasonality", {}).setdefault("rows", []).extend(points)
            result.provenance.append(self.provenance(
                source_id=f"google-trends:{path.name}",
                name=path.name,
                used_for="②谷歌趋势",
            ))
        if not any_ok and not result.gaps:
            result.gaps.append(self.gap("google_trends", "未能解析官方 CSV。", sheets=["②谷歌趋势"]))
        return result
