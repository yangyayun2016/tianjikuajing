# -*- coding: utf-8 -*-
"""user-sif MCP mapping.

This module does not call the MCP itself (the agent does). It documents the
recommended call plan and maps saved tool responses into the report JSON.
Never invent values when a key is absent. Prefer private user-sif over
public MyLevis Hub SIF. Use returnFields narrowly to conserve quota.

Verified connected (2026-12-04): user-sif, 37 tools. sif_catalog cost is 0.
Do not burn paid quota on demo pulls unless confirming field names, and then
record that quota was spent.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .base import AdapterResult, BaseAdapter

# Sheets this adapter can actually populate when the corresponding tool
# response is present. Everything else stays export/manual/源数据不足.
FILLABLE_SHEETS = {
    "③站内竞争情况": [
        "market_get_keyword_demand",
        "market_get_keyword_history",
        "market_get_keyword_root_trend",
        "market_get_keyword_competition",
        "market_get_asin_keyword_signals",
        "market_get_asin_aba_footprint",
        "market_screen_keyword_opportunities",
        "ops_get_listing_keyword_distribution",
    ],
    "top200数据": [
        "market_get_keyword_root_competitors",
        "market_discover_competitors",
        "market_get_asin_profile",
        "ops_get_asin_sales_list",
    ],
    "④top100打标数据": [
        "market_get_keyword_root_competitors",
        "market_discover_competitors",
        "market_get_asin_profile",
    ],
    "⑤市场大盘分析": [
        "market_get_keyword_root_competitors",
        "market_get_keyword_root_trend",
        "market_get_keyword_history",
    ],
    "⑥竞品分析": [
        "market_get_keyword_root_competitors",
        "market_discover_competitors",
        "market_get_asin_profile",
        "ads_get_asin_ad_structure",
        "ads_get_asin_ad_historical_feature_profile",
        "ads_get_asin_ad_traffic_trend",
        "ops_get_listing_traffic_overview",
    ],
    "⑦QA&RV分析": [
        "market_get_asin_profile",  # stars / review count only; not QA text or return rate
    ],
    "⑧单品利润测算": [
        "market_estimate_profit_threshold",  # procurement ceiling only, not a full P&L
    ],
    "⑱机会点与空白市场": [
        "market_screen_keyword_opportunities",
        "market_assess_keyword_promotion",
    ],
}

# First-time competitor discovery must use market_get_keyword_root_competitors,
# not market_discover_competitors (the latter is a deep-dive tool).
SUGGESTED_CALL_PLAN = [
    {
        "order": 1,
        "tool": "query_quota",
        "when": "Always, before paid pulls, or on auth/quota failure.",
        "cost_note": "Check remaining quota; stop inventing on failure.",
        "args_template": {},
    },
    {
        "order": 2,
        "tool": "sif_catalog",
        "when": "Optional. Cost is 0. Use to confirm tool list and per-call cost.",
        "args_template": {"returnFields": ["title", "categories"]},
    },
    {
        "order": 3,
        "tool": "market_get_asin_profile",
        "when": "For each seed / competitor ASIN.",
        "args_template": {"asin": "{asin}", "country": "{marketplace}"},
        "maps_to": "competitors.asin_matrix / top200 / top100_tags profile columns",
    },
    {
        "order": 4,
        "tool": "market_get_keyword_root_competitors",
        "when": "First-time competitor discovery for a head keyword or root.",
        "args_template": {"keyword_root": "{keyword_root}", "country": "{marketplace}"},
        "maps_to": "⑥竞品分析, top200, ⑤集中度/领导者强度/长尾空间 if returned",
    },
    {
        "order": 5,
        "tool": "market_get_keyword_demand",
        "when": "Lifecycle / demand stage of a precise keyword.",
        "args_template": {"keyword": "{keyword}", "country": "{marketplace}"},
        "maps_to": "③站内竞争情况 notes; not a substitute for Google Trends",
    },
    {
        "order": 6,
        "tool": "market_get_keyword_history",
        "when": "ABA search volume / rank / Top3 concentration time series.",
        "args_template": {
            "keyword": "{keyword}",
            "country": "{marketplace}",
            "start_date": "{start}",
            "end_date": "{end}",
        },
        "maps_to": "③月搜索量/ABA; ⑤ if concentration series is returned",
    },
    {
        "order": 7,
        "tool": "market_get_keyword_root_trend",
        "when": "How large is the root vs the exact term (demand boundary).",
        "args_template": {"keyword_root": "{keyword_root}", "country": "{marketplace}"},
        "maps_to": "③集中度; ⑤市场体量定性（若返回）",
    },
    {
        "order": 8,
        "tool": "market_get_keyword_competition",
        "when": "Share landscape for a precise keyword (paginate; keep pages modest).",
        "args_template": {"keyword": "{keyword}", "country": "{marketplace}", "pageNum": 1},
        "maps_to": "⑥竞品 / top listings shares",
    },
    {
        "order": 9,
        "tool": "market_screen_keyword_opportunities",
        "when": "Screen opportunity terms under a root.",
        "args_template": {"keyword_root": "{keyword_root}", "country": "{marketplace}"},
        "maps_to": "⑱机会点（关键词向）; ③扩展词",
    },
    {
        "order": 10,
        "tool": "ops_get_listing_traffic_overview",
        "when": "For a known ASIN, natural vs SP/SB/SBV mix.",
        "args_template": {"asin": "{asin}", "country": "{marketplace}"},
        "maps_to": "⑥广告/流量结构摘要",
    },
    {
        "order": 11,
        "tool": "ads_get_asin_ad_structure",
        "when": "Competitor or seed ASIN ad architecture (after profile).",
        "args_template": {"asin": "{asin}", "country": "{marketplace}"},
        "maps_to": "⑥广告结构摘要",
    },
    {
        "order": 12,
        "tool": "market_estimate_profit_threshold",
        "when": "Only if the user supplies a target price and margin.",
        "args_template": {"country": "{marketplace}"},
        "maps_to": "⑧采购成本上限（不是完整利润表）",
    },
    {
        "order": 13,
        "tool": "market_discover_competitors",
        "when": "Deep-dive on an already discovered competitor set — not first discovery.",
        "args_template": {"country": "{marketplace}"},
        "maps_to": "⑥ / ⑤ 四维分布（价格带/评论门槛/真实销量/竞争姿态）",
    },
]

CANNOT_FILL = [
    "②谷歌趋势（官方 Trends CSV / 未来 Trends MCP）",
    "⑩供应商初步审查表（手工 / 工厂资料）",
    "⑪产品规格书大部分字段（手工 / 1688 / 卖家精灵导出）",
    "⑫产品立项表会签与预算（手工）",
    "⑬产品上市时间排期（手工）",
    "⑭专利检索（PatSnap / 智慧芽官方报告）",
    "⑮产品类型拆解的场景人群图片（手工 / 其他导出）",
    "⑯参数配置调研的工程参数（手工 / 其他导出）",
    "⑰ 1688 供货卡（1688 官方页面或附件）",
    "⑳ SOP 门禁对照事实可引用本适配器已填指标，但框架本身不是 SIF",
    "㉑立项检查清单的商探后台字段（需相应导出）",
    "㉒ VOC 文本（评论原句通常来自卖家精灵/ Sorftime / 手工）",
    "⑦ 退货率与 QA 原文（profile 只有评分和评论数）",
    "① 宏观政策/人口等（手工）；行业容量仅当 SIF 词根工具返回相应字段时部分可填",
]


def _as_list(payload: Any) -> list:
    if payload is None:
        return []
    if isinstance(payload, list):
        return payload
    if isinstance(payload, dict):
        for key in ("items", "data", "rows", "results", "list", "keywords", "competitors",
                    "top_competitors", "asins", "records"):
            val = payload.get(key)
            if isinstance(val, list):
                return val
    return []


def _pick(d: dict, *keys, default=None):
    if not isinstance(d, dict):
        return default
    for k in keys:
        if k in d and d[k] is not None and d[k] != "":
            return d[k]
    return default


def _walk_payload(payload: Any) -> dict:
    """Return the most likely business object (unwrap common envelopes)."""
    if not isinstance(payload, dict):
        return {}
    for key in ("data", "result", "payload", "body"):
        inner = payload.get(key)
        if isinstance(inner, dict):
            return inner
    return payload


class SifAdapter(BaseAdapter):
    name = "user-sif"
    source_type = "mcp:user-sif"

    def suggested_call_plan(self, meta: dict | None = None) -> list[dict]:
        meta = meta or {}
        country = meta.get("marketplace") or "US"
        plan = []
        for step in SUGGESTED_CALL_PLAN:
            item = dict(step)
            args = dict(step.get("args_template") or {})
            for k, v in list(args.items()):
                if isinstance(v, str):
                    args[k] = (v.replace("{marketplace}", country)
                               .replace("{asin}", (meta.get("asins") or [""])[0] if isinstance(meta.get("asins"), list) else str(meta.get("asins") or ""))
                               .replace("{keyword}", (meta.get("keywords") or [""])[0] if isinstance(meta.get("keywords"), list) else str(meta.get("keywords") or ""))
                               .replace("{keyword_root}", (meta.get("keyword_root") or (meta.get("keywords") or [""])[0] if isinstance(meta.get("keywords"), list) else "") or "")
                               .replace("{start}", (meta.get("time_window") or {}).get("start") or "")
                               .replace("{end}", (meta.get("time_window") or {}).get("end") or ""))
            item["args_template"] = args
            plan.append(item)
        return plan

    def ingest(self, context: dict) -> AdapterResult:
        result = AdapterResult(adapter=self.name)
        responses = list(context.get("responses") or [])
        # Also accept a directory of raw JSON dumps.
        raw_dir = context.get("response_dir")
        if raw_dir:
            responses.extend(self._load_dir(Path(raw_dir)))
        if not responses:
            result.gaps.append(self.gap(
                "user-sif",
                "未提供任何 user-sif 工具响应。请由智能体按 suggested_call_plan 调用 MCP，并将原始 JSON 交给本适配器。",
                sheets=list(FILLABLE_SHEETS),
                expected="user-sif MCP",
            ))
            return result

        for item in responses:
            tool = item.get("tool") or item.get("tool_name") or item.get("name")
            payload = item.get("payload") if "payload" in item else item.get("response") or item.get("data") or item
            if not tool:
                result.warnings.append("跳过一条无 tool 名称的响应")
                continue
            fragment = self.parse_tool_response(tool, payload, context.get("meta") or {})
            if fragment:
                result.data = self._merge(result.data, fragment)
                result.provenance.append(self.provenance(
                    source_id=f"user-sif:{tool}",
                    name=tool,
                    used_for=", ".join(fragment.keys()),
                    retrieved_at=str(item.get("retrieved_at") or ""),
                    notes="parsed from saved MCP response; missing keys left blank",
                ))
        if not result.data:
            result.gaps.append(self.gap(
                "user-sif.parse",
                "已提供响应，但未能映射到已知字段（可能是工具改版或 returnFields 过窄）。已保留缺口，未编造数字。",
                sheets=list(FILLABLE_SHEETS),
                expected="user-sif MCP",
            ))
        return result

    def _load_dir(self, path: Path) -> list[dict]:
        items = []
        if not path.exists():
            return items
        for fp in sorted(path.glob("*.json")):
            try:
                payload = json.loads(fp.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                continue
            tool = fp.stem.split("__")[0]
            if isinstance(payload, dict) and payload.get("tool"):
                items.append(payload)
            else:
                items.append({"tool": tool, "payload": payload, "retrieved_at": ""})
        return items

    @staticmethod
    def _merge(a: dict, b: dict) -> dict:
        from .base import deep_merge
        return deep_merge(a, b)

    def parse_tool_response(self, tool_name: str, payload: Any, meta: dict | None = None) -> dict:
        meta = meta or {}
        fn = {
            "market_get_asin_profile": self._parse_asin_profile,
            "market_get_keyword_root_competitors": self._parse_root_competitors,
            "market_get_keyword_competition": self._parse_competition,
            "market_get_keyword_history": self._parse_keyword_history,
            "market_get_keyword_demand": self._parse_keyword_demand,
            "market_get_keyword_root_trend": self._parse_root_trend,
            "market_screen_keyword_opportunities": self._parse_opportunities,
            "market_discover_competitors": self._parse_discover,
            "market_estimate_profit_threshold": self._parse_profit_threshold,
            "market_get_asin_keyword_signals": self._parse_keyword_signals,
            "market_get_asin_aba_footprint": self._parse_aba_footprint,
            "ads_get_asin_ad_structure": self._parse_ad_structure,
            "ads_get_asin_ad_historical_feature_profile": self._parse_ad_profile,
            "ops_get_listing_traffic_overview": self._parse_traffic_overview,
            "ops_get_asin_sales_list": self._parse_sales_list,
        }.get(tool_name)
        if not fn:
            return {}
        return fn(payload, meta)

    def _parse_asin_profile(self, payload: Any, meta: dict) -> dict:
        obj = _walk_payload(payload)
        if not obj:
            return {}
        asin = _pick(obj, "asin", "ASIN", "asinCode")
        row = {
            "asin": asin,
            "brand": _pick(obj, "brand", "brandName"),
            "title": _pick(obj, "title", "productTitle", "name"),
            "price": _pick(obj, "price", "currentPrice", "amount"),
            "stars": _pick(obj, "stars", "rating", "star", "avgStar"),
            "reviews": _pick(obj, "reviews", "reviewCount", "ratingsCount", "commentCount"),
            "bsr": _pick(obj, "bsr", "bsrRank", "categoryRank"),
            "first_available": _pick(obj, "firstAvailable", "availableDate", "openDate", "launchedAt"),
            "variation_count": _pick(obj, "variationCount", "variations", "variantCount"),
            "source": "user-sif:market_get_asin_profile",
        }
        # drop keys that are still None so the builder marks them missing
        row = {k: v for k, v in row.items() if v is not None}
        out: dict = {}
        if asin or len(row) > 1:
            out.setdefault("competitors", {}).setdefault("asin_matrix", {}).setdefault("rows", []).append(row)
            listing = dict(row)
            out.setdefault("top200", {}).setdefault("rows", []).append(listing)
        return out

    def _parse_root_competitors(self, payload: Any, meta: dict) -> dict:
        obj = _walk_payload(payload)
        rows = []
        for item in _as_list(obj) or _as_list(payload):
            if not isinstance(item, dict):
                continue
            rows.append({
                "asin": _pick(item, "asin", "ASIN"),
                "brand": _pick(item, "brand", "brandName"),
                "title": _pick(item, "title", "productTitle"),
                "price": _pick(item, "price"),
                "source": "user-sif:market_get_keyword_root_competitors",
                **{k: item[k] for k in item if k in {"monthly_units", "monthlyUnits", "share", "total_share"} and item[k] is not None},
            })
        out: dict = {}
        if rows:
            out.setdefault("top200", {}).setdefault("rows", []).extend(rows)
            out.setdefault("competitors", {}).setdefault("asin_matrix", {}).setdefault("rows", []).extend(rows)
        metrics = []
        for key, label in (
            ("concentration", "市场集中度"),
            ("market_concentration", "市场集中度"),
            ("leader_strength", "领导者强度"),
            ("long_tail", "长尾空间"),
            ("long_tail_space", "长尾空间"),
        ):
            val = _pick(obj, key)
            if val is not None:
                metrics.append({
                    "indicator": label,
                    "scope": _pick(obj, "keyword_root", "keyword", default="") or "user-sif 词根竞品宏观判断",
                    "value": val,
                    "unit": "",
                    "source": "user-sif:market_get_keyword_root_competitors",
                    "notes": "字段原样转录，不改写口径",
                })
        if metrics:
            out.setdefault("market_dashboard", {}).setdefault("metrics", {}).setdefault("rows", []).extend(metrics)
        return out

    def _parse_competition(self, payload: Any, meta: dict) -> dict:
        obj = _walk_payload(payload)
        rows = []
        for item in _as_list(obj) or _as_list(obj.get("top_competitors") if isinstance(obj, dict) else None):
            if not isinstance(item, dict):
                continue
            rows.append({
                "asin": _pick(item, "asin", "ASIN"),
                "brand": _pick(item, "brand"),
                "title": _pick(item, "title"),
                "price": _pick(item, "price"),
                "source": "user-sif:market_get_keyword_competition",
            })
        out: dict = {}
        if rows:
            out.setdefault("competitors", {}).setdefault("asin_matrix", {}).setdefault("rows", []).extend(rows)
            out.setdefault("top200", {}).setdefault("rows", []).extend(rows)
        return out

    def _parse_keyword_history(self, payload: Any, meta: dict) -> dict:
        obj = _walk_payload(payload)
        series = _as_list(obj) or _as_list(obj.get("history") if isinstance(obj, dict) else None)
        keyword = _pick(obj, "keyword", "searchTerm", "term") or (meta.get("keywords") or [None])[0] if isinstance(meta.get("keywords"), list) else None
        # Use the latest non-null search volume if present; do not invent.
        latest = None
        for item in reversed(series):
            if not isinstance(item, dict):
                continue
            vol = _pick(item, "abaSearchVolume", "searchVolume", "aba_search_volume", "search_volume", "volume")
            if vol is not None:
                latest = item
                break
        out: dict = {}
        if latest is not None:
            vol = _pick(latest, "abaSearchVolume", "searchVolume", "aba_search_volume", "search_volume", "volume")
            aba = _pick(latest, "abaRank", "aba_rank", "rank")
            out.setdefault("keywords", {}).setdefault("primary", {}).setdefault("rows", []).append({
                "keyword": keyword,
                "monthly_search_volume": vol,
                "aba_rank": aba,
                "source": "user-sif:market_get_keyword_history",
                "notes": "取历史序列中最后一条非空搜索量，未对缺失期补 0",
            })
        return out

    def _parse_keyword_demand(self, payload: Any, meta: dict) -> dict:
        obj = _walk_payload(payload)
        if not obj:
            return {}
        keyword = _pick(obj, "keyword", "searchTerm") or ""
        stage = _pick(obj, "stage", "lifecycle", "demandStage", "lifeCycle")
        timing = _pick(obj, "timing", "action", "suggestion")
        text_parts = [p for p in (stage, timing) if p]
        if not text_parts:
            return {}
        return {
            "keywords": {
                "primary": {
                    "rows": [{
                        "keyword": keyword or None,
                        "source": "user-sif:market_get_keyword_demand",
                        "notes": "；".join(str(x) for x in text_parts),
                    }]
                }
            }
        }

    def _parse_root_trend(self, payload: Any, meta: dict) -> dict:
        obj = _walk_payload(payload)
        if not obj:
            return {}
        root = _pick(obj, "keyword_root", "keywordRoot", "root")
        exact = _pick(obj, "exactSearchVolume", "exact_volume", "keywordSearchVolume")
        total = _pick(obj, "rootSearchVolume", "root_volume", "totalSearchVolume")
        rows = []
        if exact is not None:
            rows.append({
                "keyword": root,
                "monthly_search_volume": exact,
                "source": "user-sif:market_get_keyword_root_trend",
                "notes": "精确词搜索量（若字段存在）",
            })
        conc_rows = []
        if exact is not None and total is not None:
            conc_rows.append({
                "product": meta.get("product_name_zh") or "",
                "scope": f"词根 {root}：精确词 vs 词根综合量",
                "conclusion": f"精确词 {exact}；词根综合 {total}",
                "source": "user-sif:market_get_keyword_root_trend",
                "notes": "只转录返回值，不自行计算占比（除非两个字段都在且调用方已提供占比字段）",
            })
        share = _pick(obj, "concentration", "demandConcentration")
        if share is not None:
            conc_rows.append({
                "product": meta.get("product_name_zh") or "",
                "scope": f"词根 {root} 需求集中度",
                "conclusion": share,
                "source": "user-sif:market_get_keyword_root_trend",
                "notes": "原字段转录",
            })
        out: dict = {}
        if rows:
            out.setdefault("keywords", {}).setdefault("primary", {}).setdefault("rows", []).extend(rows)
        if conc_rows:
            out.setdefault("keywords", {}).setdefault("concentration", {}).setdefault("rows", []).extend(conc_rows)
        return out

    def _parse_opportunities(self, payload: Any, meta: dict) -> dict:
        rows = []
        for item in _as_list(payload) or _as_list(_walk_payload(payload)):
            if not isinstance(item, dict):
                continue
            rows.append({
                "segment": _pick(item, "keyword", "term", "searchTerm"),
                "description": _pick(item, "signal", "reason", "opportunity", "notes"),
                "source": "user-sif:market_screen_keyword_opportunities",
                "notes": _pick(item, "searchVolume", "search_volume", default=""),
            })
        if not rows:
            return {}
        return {"opportunities": {"segments": {"rows": rows, "status": "partial"}}}

    def _parse_discover(self, payload: Any, meta: dict) -> dict:
        obj = _walk_payload(payload)
        metrics = []
        # Four-dimension distributions are qualitative structures; only copy
        # explicit numeric summaries if present — never invent bins.
        if isinstance(obj, dict):
            for key, label in (
                ("priceBand", "价格带分布"),
                ("price_band", "价格带分布"),
                ("reviewThreshold", "评论门槛分布"),
                ("salesDistribution", "真实销量分布"),
                ("posture", "竞争姿态分布"),
            ):
                val = obj.get(key)
                if isinstance(val, (str, int, float)):
                    metrics.append({
                        "indicator": label,
                        "scope": "user-sif market_discover_competitors",
                        "value": val,
                        "unit": "",
                        "source": "user-sif:market_discover_competitors",
                        "notes": "原字段转录；分布明细若为对象则见附件，不在此拆造数字",
                    })
        out: dict = {}
        if metrics:
            out.setdefault("market_dashboard", {}).setdefault("metrics", {}).setdefault("rows", []).extend(metrics)
        return out

    def _parse_profit_threshold(self, payload: Any, meta: dict) -> dict:
        obj = _walk_payload(payload)
        ceiling = _pick(obj, "maxPurchaseCost", "purchaseCostCeiling", "max_cost", "threshold", "costLimit")
        currency = _pick(obj, "currency", "unit") or ""
        if ceiling is None:
            return {}
        return {
            "profit": {
                "rows": [{
                    "item": "采购成本（$）" if not currency or str(currency).upper() in {"USD", "$", "US$"} else "采购成本（人民币）",
                    "value": ceiling,
                    "unit": currency or "$",
                    "hint": "SIF 采购成本上限反推，不是完整利润表",
                    "source": "user-sif:market_estimate_profit_threshold",
                    "notes": "仅在用户提供目标售价与毛利率后有效",
                }],
                "status": "partial",
            }
        }

    def _parse_keyword_signals(self, payload: Any, meta: dict) -> dict:
        rows = []
        for item in _as_list(payload) or _as_list(_walk_payload(payload)):
            if not isinstance(item, dict):
                continue
            rows.append({
                "keyword": _pick(item, "keyword", "term"),
                "monthly_search_volume": _pick(item, "searchVolume", "search_volume", "abaSearchVolume"),
                "source": "user-sif:market_get_asin_keyword_signals",
                "notes": _pick(item, "health", "channel", "notes", default=""),
            })
        if not rows:
            return {}
        return {"keywords": {"primary": {"rows": rows, "status": "partial"}}}

    def _parse_aba_footprint(self, payload: Any, meta: dict) -> dict:
        rows = []
        for item in _as_list(payload) or _as_list(_walk_payload(payload)):
            if not isinstance(item, dict):
                continue
            rows.append({
                "keyword": _pick(item, "keyword", "term"),
                "aba_rank": _pick(item, "rank", "abaRank", "aba_rank"),
                "source": "user-sif:market_get_asin_aba_footprint",
            })
        if not rows:
            return {}
        return {"keywords": {"primary": {"rows": rows, "status": "partial"}}}

    def _parse_ad_structure(self, payload: Any, meta: dict) -> dict:
        obj = _walk_payload(payload)
        if not obj:
            return {}
        asin = _pick(obj, "asin") or (meta.get("asins") or [None])[0] if isinstance(meta.get("asins"), list) else None
        # Keep a short textual summary of keys that exist; do not invent counts.
        parts = []
        for key in ("spCampaignCount", "sbCampaignCount", "sbvCampaignCount",
                    "sp_count", "sb_count", "sbv_count", "summary", "dominantType"):
            if key in obj and obj[key] is not None:
                parts.append(f"{key}={obj[key]}")
        if not parts:
            return {}
        return {
            "competitors": {
                "asin_matrix": {
                    "rows": [{
                        "asin": asin,
                        "ad_structure": "；".join(parts),
                        "source": "user-sif:ads_get_asin_ad_structure",
                    }]
                }
            }
        }

    def _parse_ad_profile(self, payload: Any, meta: dict) -> dict:
        obj = _walk_payload(payload)
        if not obj:
            return {}
        text = _pick(obj, "summary", "profile", "dominantType", "phase")
        if text is None:
            return {}
        asin = _pick(obj, "asin")
        return {
            "competitors": {
                "asin_matrix": {
                    "rows": [{
                        "asin": asin,
                        "ad_structure": text,
                        "source": "user-sif:ads_get_asin_ad_historical_feature_profile",
                    }]
                }
            }
        }

    def _parse_traffic_overview(self, payload: Any, meta: dict) -> dict:
        obj = _walk_payload(payload)
        if not obj:
            return {}
        parts = []
        for key in ("naturalShare", "organicShare", "spShare", "sbShare", "sbvShare",
                    "natural_share", "ad_share", "summary"):
            if key in obj and obj[key] is not None:
                parts.append(f"{key}={obj[key]}")
        if not parts:
            return {}
        asin = _pick(obj, "asin")
        return {
            "competitors": {
                "asin_matrix": {
                    "rows": [{
                        "asin": asin,
                        "ad_structure": "流量构成：" + "；".join(parts),
                        "source": "user-sif:ops_get_listing_traffic_overview",
                    }]
                }
            }
        }

    def _parse_sales_list(self, payload: Any, meta: dict) -> dict:
        rows = []
        for item in _as_list(payload) or _as_list(_walk_payload(payload)):
            if not isinstance(item, dict):
                continue
            rows.append({
                "asin": _pick(item, "asin", "ASIN"),
                "title": _pick(item, "title"),
                "price": _pick(item, "price"),
                "monthly_units": _pick(item, "boughtInPastMonth", "monthlyUnits", "units", "monthly_units"),
                "source": "user-sif:ops_get_asin_sales_list",
            })
        if not rows:
            return {}
        return {"top200": {"rows": rows, "status": "partial"}}
