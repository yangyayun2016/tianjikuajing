# -*- coding: utf-8 -*-
"""Data-driven builders for the 26-sheet 综合维度市场调研 workbook.

Every builder keeps headers even when a section has no rows, and writes
「源数据不足」 instead of inventing numbers. Complementary-category blocks
are always labeled with that category's name.
"""
from __future__ import annotations

from openpyxl.utils import get_column_letter

from . import defaults as D
from .context import (
    ReportContext,
    cell_value,
    fill_status_label,
    has_rows,
    is_blank,
    purchase_rate,
    row_get,
    section_note,
    section_rows,
    section_status,
    status_fill,
)
from .styles import (
    BLUE_HD, COMP_FILL, COMP_HD, GRAY_HD, GRAY_LT, GREEN, GREEN_DK, GREEN_LT,
    MISSING, MISSING_FILL, NOTE, ORANGE, RED_HD, TEXT, WHITE, YELLOW_LT,
    add_image, apply, complementary_banner, header_row, merge, missing_banner,
    remark, section_bar, set_cols, set_row, setup_sheet, title_bar, write_row,
    zebra, med_green,
)


def _note_row(ws, row, cols, text, fill=YELLOW_LT, height=24):
    merge(ws, f"A{row}", f"{get_column_letter(cols)}{row}")
    apply(ws.cell(row, 1), value=text, size=9, italic=True, color=NOTE, fill_rgb=fill)
    for c in range(2, cols + 1):
        apply(ws.cell(row, c), fill_rgb=fill)
    set_row(ws, row, height)


def _row_values(row, keys, n=None):
    if isinstance(row, (list, tuple)):
        vals = list(row)
    else:
        vals = [row_get(row, k, default=None) for k in keys]
    if n is not None:
        if len(vals) < n:
            vals = vals + [None] * (n - len(vals))
        vals = vals[:n]
    return [cell_value(v) for v in vals]


def _write_data_rows(ws, start, rows, keys, n_cols, empty_banner_fn=None, row_height=24, complementary=False):
    if not rows:
        if empty_banner_fn:
            empty_banner_fn(start)
            return start + 1
        write_row(ws, start, [MISSING] + [""] * (n_cols - 1), fill_rgb=MISSING_FILL, height=row_height)
        return start + 1
    for i, row in enumerate(rows):
        fill = COMP_FILL if complementary else zebra(i)
        write_row(ws, start + i, _row_values(row, keys, n_cols), fill_rgb=fill, height=row_height)
    return start + len(rows)


def _sources(ctx, section=None, fallback=""):
    note = section_note(section) if section is not None else ""
    return note or fallback or ctx.sources_checked()


# ---------------------------------------------------------------------------
# 项目封面
# ---------------------------------------------------------------------------
def sheet_cover(wb, ctx: ReportContext):
    ws = wb.create_sheet("项目封面")
    set_cols(ws, {1: 4, **{i: 8 for i in range(2, 10)},
                  10: 16, 11: 12, 12: 12, 13: 12, 14: 14, 15: 12, 16: 12,
                  17: 12, 18: 12, 19: 12, 20: 10, 21: 10, 22: 10, 23: 12, 24: 12})
    for r in range(1, 46):
        for c in range(10, 25):
            apply(ws.cell(r, c), fill_rgb=GRAY_LT, border=False)
        set_row(ws, r, 18)

    title = f"{ctx.product_zh}产品调研"
    if ctx.product_en:
        title += f"  /  {ctx.product_en} 综合维度市场调研报告"
    else:
        title += "  /  综合维度市场调研报告"
    merge(ws, "J1", "X3")
    apply(ws["J1"], value=title, size=18, bold=True, fill_rgb=GREEN, h="center", v="center", border=False)
    for c in range(11, 25):
        for r in range(1, 4):
            apply(ws.cell(r, c), fill_rgb=GREEN, border=False)
    set_row(ws, 1, 28); set_row(ws, 2, 22); set_row(ws, 3, 22)

    cover = ctx.data.get("cover") or {}
    kw = cover.get("keywords_text") or ctx.keywords_text
    date_s = cover.get("report_date") or ctx.date_label
    rid = cover.get("report_id") or ctx.report_id or MISSING
    pairs = [
        ("J4", "K6", "J4", "英文关键词", True),
        ("L4", "N6", "L4", cell_value(kw), False),
        ("O4", "P6", "O4", "调研时间", True),
        ("Q4", "S6", "Q4", cell_value(date_s), False),
        ("T4", "U6", "T4", "编号", True),
        ("V4", "X6", "V4", cell_value(rid), False),
    ]
    for a, b, write, text, is_label in pairs:
        merge(ws, a, b)
        apply(ws[write], value=text, size=11, bold=is_label,
              fill_rgb=GRAY_HD if is_label else WHITE, h="center", v="center")

    scope = cover.get("category_scope") or ctx.category_scope
    scope_txt = f"中文品名：{ctx.product_zh}"
    if scope:
        scope_txt += f"    ｜    品类范围：{scope}"
    else:
        scope_txt += f"    ｜    品类范围：{MISSING}"
    if ctx.marketplace:
        scope_txt += f"    ｜    站点：{ctx.marketplace}"
    merge(ws, "J7", "X8")
    apply(ws["J7"], value=scope_txt, size=10, fill_rgb=GREEN_LT, h="left", v="center", border=False)
    for c in range(11, 25):
        apply(ws.cell(7, c), fill_rgb=GREEN_LT, border=False)
        apply(ws.cell(8, c), fill_rgb=GREEN_LT, border=False)
    set_row(ws, 7, 20); set_row(ws, 8, 20)

    merge(ws, "J9", "X11")
    apply(ws["J9"], value="阅读须知", size=16, bold=True, fill_rgb=GRAY_HD, h="left", v="center")
    for r in range(9, 12):
        for c in range(10, 25):
            apply(ws.cell(r, c), fill_rgb=GRAY_HD, border=False)
        set_row(ws, r, 18)
    set_row(ws, 9, 22)

    notes = cover.get("reading_notes") or D.DEFAULT_READING_NOTES
    if isinstance(notes, list):
        notes_text = "\n\n".join(
            (n if str(n).lstrip()[:2].rstrip(".").isdigit() or str(n)[:1].isdigit() else f"{i}. {n}")
            if False else (n if str(n)[:1].isdigit() else f"{i}. {n}")
            for i, n in enumerate(notes, 1)
        )
    else:
        notes_text = str(notes)
    merge(ws, "J12", "X39")
    apply(ws["J12"], value=notes_text, size=10, fill_rgb=WHITE, h="left", v="top")
    for r in range(12, 40):
        for c in range(10, 25):
            apply(ws.cell(r, c), fill_rgb=WHITE, border=False)
        set_row(ws, r, 16)
    ws["J12"].border = med_green

    footer = cover.get("footer") or D.COVER_FOOTER
    merge(ws, "J41", "X45")
    apply(ws["J41"], value=footer, size=9, italic=True, color=NOTE, fill_rgb=GRAY_LT, h="left", v="center", border=False)
    for r in range(41, 46):
        set_row(ws, r, 16)
        for c in range(10, 25):
            apply(ws.cell(r, c), fill_rgb=GRAY_LT, border=False)

    setup_sheet(ws, ctx, tab_color=GREEN, freeze=None, print_title_rows=None, landscape=True)
    ctx.rec("项目封面", "封面信息与阅读须知", "filled", "meta / cover")
    return ws


# ---------------------------------------------------------------------------
# 目录与数据说明
# ---------------------------------------------------------------------------
def sheet_toc(wb, ctx: ReportContext, sheet_names: dict):
    ws = wb.create_sheet("目录与数据说明")
    set_cols(ws, [8, 32, 22, 22, 14, 55, 20, 18])
    title_bar(ws, 1, 1, 6, "目录与数据说明（综合维度整合）")
    _note_row(ws, 2, 6, "本页为导航、填写状态与数据出处。来源必须可追溯；缺失章节保留表头并标「源数据不足」，缺失不是 0。")
    header_row(ws, 3, ["序号", "工作表", "对应模板模块", "来源侧重", "填写状态", "说明"], fill_rgb=GREEN_DK)

    toc_override = {r.get("sheet"): r for r in section_rows(ctx.data.get("toc")) if isinstance(r, dict) and r.get("sheet")}
    for i, spec in enumerate(D.SHEET_SPECS):
        actual = sheet_names.get(spec["key"], spec["name"])
        over = toc_override.get(actual) or toc_override.get(spec["name"]) or {}
        # derive status from recorded section statuses if not overridden
        related = [s for s in ctx.statuses if s["sheet"] == actual or s["sheet"] == spec["name"]]
        if over.get("status"):
            st = over["status"]
        elif related:
            flags = {s["status"] for s in related}
            if flags <= {"filled"}:
                st = "filled"
            elif flags <= {"missing"}:
                st = "missing"
            else:
                st = "partial"
        else:
            st = "missing" if spec["key"] not in {"cover", "toc"} else "filled"
        focus = over.get("focus") or spec["focus"]
        note = over.get("notes") or over.get("说明") or ""
        if not note:
            if st == "missing":
                note = "保留栏目结构；当前无输入数据，已标「源数据不足」。"
            elif st == "partial":
                note = "部分字段已填写，其余为「源数据不足」。"
            else:
                note = "已按输入填写。"
        write_row(
            ws, 4 + i,
            [over.get("index") or spec["index"], actual, spec["template_module"], focus, fill_status_label(st), note],
            fill_rgb=status_fill(st), height=22,
        )

    r = 4 + len(D.SHEET_SPECS)
    r += 1
    section_bar(ws, r, 1, 6, "数据出处（provenance）")
    r += 1
    header_row(ws, r, ["来源标识", "类型", "名称 / 工具", "用于工作表或字段", "获取时间", "备注"], fill_rgb=ORANGE)
    r += 1
    prov = ctx.data.get("provenance") or ctx.meta.get("sources") or []
    if not prov:
        write_row(ws, r, [MISSING, "未提供出处清单", "请在 provenance 中登记 MCP 工具、官方导出文件或手工录入", "", "", ""],
                  fill_rgb=MISSING_FILL, height=28)
        ctx.rec("目录与数据说明", "数据出处", "missing", "未提供 provenance")
        r += 1
    else:
        keys = ("source_id", "source_type", "name", "used_for", "retrieved_at", "notes")
        for i, item in enumerate(prov):
            if isinstance(item, str):
                vals = [item, "", item, "", "", ""]
            else:
                vals = _row_values(item, keys, 6)
            write_row(ws, r + i, vals, fill_rgb=zebra(i), height=22)
        r += len(prov)
        ctx.rec("目录与数据说明", "数据出处", "filled", "provenance")

    remark(ws, r + 1, 1, 6,
           "禁止串数：互补品类的 TAM、CR、退货率、认证、品牌梯队不得写作主体产品数字。"
           "SOP 阈值默认只作对照。购买率仅为同时具备搜索量与购买量时的测算。",
           height=32)
    setup_sheet(ws, ctx, tab_color=GREEN, freeze="A4")
    ctx.rec("目录与数据说明", "全书导航", "filled", "整合")
    return ws


# ---------------------------------------------------------------------------
# ① 市场背景调查
# ---------------------------------------------------------------------------
def sheet_market_bg(wb, ctx: ReportContext):
    ws = wb.create_sheet("①市场背景调查")
    set_cols(ws, [22, 28, 22, 16, 28, 50, 16, 16])
    title_bar(ws, 1, 1, 8, "① 市场背景调查")
    _note_row(ws, 2, 8, "结构：宏观 / 行业与市场容量 / 卖家画像。口径必须写清；互补品类单独分栏并标注产品名称。")
    data = ctx.data.get("market_background") or {}
    keys = ["indicator", "scope", "value", "unit", "source", "notes"]
    headers = ["指标", "口径/对象", "数值", "单位", "来源", "原文摘录/说明", "", ""]

    section_bar(ws, 3, 1, 8, "1. 宏观分析")
    r = 4
    macro = data.get("macro") or {}
    if not has_rows(macro):
        missing_banner(ws, r, 1, 8, "宏观分析（政策、人口、渠道大盘等）", ctx.sources_checked(),
                       section_note(macro) or "未提供宏观指标。")
        ctx.rec("①市场背景调查", "1.宏观分析", "missing", ctx.sources_checked())
        r += 1
    else:
        header_row(ws, r, headers, fill_rgb=ORANGE)
        r += 1
        r = _write_data_rows(ws, r, section_rows(macro), keys, 8, row_height=28)
        ctx.rec("①市场背景调查", "1.宏观分析", section_status(macro, "filled"), _sources(ctx, macro))

    r += 1
    section_bar(ws, r, 1, 8, f"2. 行业分析 & 市场容量（{ctx.product_label}）")
    r += 1
    industry = data.get("industry_metrics") or data.get("industry") or {}
    header_row(ws, r, headers, fill_rgb=ORANGE)
    r += 1
    if not has_rows(industry):
        missing_banner(ws, r, 1, 8, "行业分析与市场容量", ctx.sources_checked(), section_note(industry))
        ctx.rec("①市场背景调查", "2.行业分析&市场容量", "missing", ctx.sources_checked())
        r += 1
    else:
        r = _write_data_rows(ws, r, section_rows(industry), keys, 8, row_height=32)
        ctx.rec("①市场背景调查", "2.行业分析&市场容量", section_status(industry, "filled"), _sources(ctx, industry))

    r += 1
    section_bar(ws, r, 1, 8, "3. 卖家画像")
    r += 1
    header_row(ws, r, ["层级", "描述", "月销量", "月销售额", "举例", "来源", "", ""], fill_rgb=ORANGE)
    r += 1
    sellers = data.get("seller_tiers") or data.get("sellers") or {}
    skeys = ["tier", "description", "monthly_units", "monthly_sales", "example", "source"]
    if not has_rows(sellers):
        missing_banner(ws, r, 1, 8, "卖家画像（店铺类型、属地、FBA/FBM、头部/腰部分层等）", ctx.sources_checked(),
                       section_note(sellers))
        ctx.rec("①市场背景调查", "3.卖家画像", "missing", ctx.sources_checked())
        r += 1
    else:
        r = _write_data_rows(ws, r, section_rows(sellers), skeys, 8, row_height=28)
        ctx.rec("①市场背景调查", "3.卖家画像", section_status(sellers, "filled"), _sources(ctx, sellers))

    comp = data.get("complementary_metrics") or {}
    if ctx.complementary_enabled or has_rows(comp):
        r += 1
        complementary_banner(ws, r, 1, 8, ctx.complementary_banner_text("行业/容量对照"))
        r += 1
        header_row(ws, r, ["产品（必须保留）", "指标", "数值", "时间", "来源（注明）", "原文要点", "", ""], fill_rgb=COMP_HD)
        r += 1
        ckeys = ["product", "indicator", "value", "time", "source", "notes"]
        if not has_rows(comp):
            write_row(ws, r, [ctx.complementary_label, MISSING, MISSING, MISSING, ctx.sources_checked(), "未提供互补品类指标", "", ""],
                      fill_rgb=MISSING_FILL, height=24)
            r += 1
        else:
            r = _write_data_rows(ws, r, section_rows(comp), ckeys, 8, row_height=28, complementary=True)
        ctx.rec("①市场背景调查", "互补品类指标", section_status(comp, "filled" if has_rows(comp) else "missing"),
                _sources(ctx, comp))

    remark(ws, r + 1, 1, 8, "同一指标若来源表述不一致，必须并列保留，不自行取中值。金额与销量口径不可互换。", height=28)
    setup_sheet(ws, ctx, tab_color=GREEN, freeze="A4")
    return ws


# ---------------------------------------------------------------------------
# ② 谷歌趋势
# ---------------------------------------------------------------------------
def sheet_trends(wb, ctx: ReportContext):
    ws = wb.create_sheet("②谷歌趋势")
    set_cols(ws, [22, 50, 28, 28, 22, 22, 16, 16])
    title_bar(ws, 1, 1, 8, "② 谷歌趋势（产品季节性 / 生命周期 / 流行区域）")
    _note_row(ws, 2, 8, "官方 Google Trends 为相对兴趣 0–100，序列之间或与 ABA 搜索量不可直接比较。优先使用官方 CSV；不要把非官方抓取当作默认来源。")
    data = ctx.data.get("google_trends") or {}

    def _block(r, title, section, headers, keys, rec_name):
        section_bar(ws, r, 1, 8, title)
        r += 1
        header_row(ws, r, headers, fill_rgb=ORANGE)
        r += 1
        if not has_rows(section):
            missing_banner(ws, r, 1, 8, rec_name, ctx.sources_checked(), section_note(section))
            ctx.rec("②谷歌趋势", rec_name, "missing", ctx.sources_checked())
            return r + 1
        r = _write_data_rows(ws, r, section_rows(section), keys, 8, row_height=28)
        ctx.rec("②谷歌趋势", rec_name, section_status(section, "filled"), _sources(ctx, section))
        for img in (section.get("images") if isinstance(section, dict) else None) or []:
            path = img.get("path") if isinstance(img, dict) else img
            cap = img.get("caption") if isinstance(img, dict) else ""
            if cap:
                apply(ws.cell(r, 1), value=cap, size=8, italic=True, color=NOTE, fill_rgb=GRAY_LT)
                merge(ws, f"A{r}", f"H{r}")
                r += 1
            add_image(ws, ctx.resolve_image(path), r, 1)
            r += 14
        return r

    h1 = ["结论要点", "源表原文 / 观察", "涉及关键词/图", "来源", "", "", "", ""]
    k1 = ["point", "text", "terms", "source"]
    r = 3
    r = _block(r, "1. 产品季节性分析", data.get("seasonality"), h1, k1, "季节性")
    r += 1
    h2 = ["判断", "原文", "来源", "说明", "", "", "", ""]
    k2 = ["judgment", "text", "source", "notes"]
    r = _block(r, "2. 产品生命周期分析", data.get("lifecycle"), h2, k2, "生命周期")
    r += 1
    r = _block(r, "3. 产品流行区域", data.get("regions"), h1, k1, "流行区域")
    r += 1
    r = _block(r, "4. 本节小结（仅基于已有源数据，不外推）", data.get("summary"), h2, k2, "小结")

    comp = data.get("complementary") or {}
    if ctx.complementary_enabled or has_rows(comp) or (isinstance(comp, dict) and comp.get("images")):
        r += 1
        complementary_banner(ws, r, 1, 8, ctx.complementary_banner_text("Google 趋势对照"))
        r += 1
        r = _block(r, f"互补：{ctx.complementary_label}", comp, h1, k1, "互补趋势")

    setup_sheet(ws, ctx, tab_color=GREEN, freeze="A4")
    return ws


# ---------------------------------------------------------------------------
# ③ 站内竞争情况
# ---------------------------------------------------------------------------
def _keyword_row(item) -> list:
    if isinstance(item, (list, tuple)):
        # pad to 12; do not compute rate unless provided
        vals = list(item) + [None] * 12
        return [cell_value(v) for v in vals[:12]]
    kw = cell_value(row_get(item, "keyword", "关键词"))
    trans = cell_value(row_get(item, "translation", "关键词翻译（报告用语）", "translation_zh"))
    sv = row_get(item, "monthly_search_volume", "search_volume", "月搜索量")
    pv = row_get(item, "monthly_purchase_volume", "purchase_volume", "月购买量")
    rate_given = row_get(item, "purchase_rate_source", "购买率（源表原值）")
    if "purchase_rate" in (item or {}) and not is_blank(item.get("purchase_rate")) and item.get("purchase_rate_is_calculated") is False:
        # explicit source rate already in purchase_rate
        rate = item.get("purchase_rate")
        rate_note = item.get("notes") or ""
    else:
        rate, rate_note = purchase_rate(sv, pv)
    aba = cell_value(row_get(item, "aba_rank", "ABA排名"))
    ac = cell_value(row_get(item, "ac_recommend", "AC推荐词"))
    rel = cell_value(row_get(item, "relevance", "相关度"))
    spr = cell_value(row_get(item, "spr", "SPR"))
    src = cell_value(row_get(item, "source", "来源"))
    note = row_get(item, "notes", "备注") or ""
    if rate_note:
        note = (note + "；" if note else "") + rate_note
    return [kw, trans, cell_value(sv), cell_value(pv), rate, aba, ac, rel,
            cell_value(rate_given), spr, src, cell_value(note) if note else ""]


def sheet_keywords(wb, ctx: ReportContext):
    ws = wb.create_sheet("③站内竞争情况")
    headers = D.KEYWORD_HEADERS
    set_cols(ws, [26, 26, 14, 14, 28, 12, 12, 10, 16, 10, 28, 36])
    title_bar(ws, 1, 1, 12, "③ 站内竞争情况（核心关键词搜索量）")
    _note_row(ws, 2, 12, "完整词库字段含 ABA/SPR/CPC 等。仅填写输入中已有的搜索量/购买量；其余列标「源数据不足」。购买率仅在同时具备搜索量与购买量时测算。")
    header_row(ws, 3, headers, fill_rgb=ORANGE, height=28)
    data = ctx.data.get("keywords") or {}
    primary = data.get("primary") or data
    rows = section_rows(primary)
    r = 4
    if not rows:
        missing_banner(ws, r, 1, 12, "核心关键词搜索量", ctx.sources_checked(), section_note(primary))
        ctx.rec("③站内竞争情况", "核心关键词搜索量", "missing", ctx.sources_checked())
        r += 1
    else:
        for i, item in enumerate(rows):
            write_row(ws, r + i, _keyword_row(item), fill_rgb=zebra(i), height=28,
                      h=["left", "left", "right", "right", "center", "center", "center", "center", "center", "center", "left", "left"])
        r += len(rows)
        # if some extended fields missing, mark partial
        missing_ext = False
        for item in rows:
            if isinstance(item, dict):
                if any(is_blank(item.get(k)) for k in ("aba_rank", "spr")):
                    missing_ext = True
        st = "partial" if missing_ext else section_status(primary, "filled")
        ctx.rec("③站内竞争情况", "核心关键词搜索量", st, _sources(ctx, primary))
        if missing_ext:
            ctx.rec("③站内竞争情况", "ABA/SPR/CPC 等扩展字段", "missing", ctx.sources_checked())

    comp = data.get("complementary") or {}
    if ctx.complementary_enabled or has_rows(comp):
        r += 1
        complementary_banner(ws, r, 1, 12, ctx.complementary_banner_text("关键词不得写入主体词表合计"))
        r += 1
        header_row(ws, r, headers, fill_rgb=COMP_HD, height=22)
        r += 1
        crows = section_rows(comp)
        if not crows:
            write_row(ws, r, [MISSING] + [""] * 11, fill_rgb=MISSING_FILL, height=22)
            r += 1
        else:
            for i, item in enumerate(crows):
                write_row(ws, r + i, _keyword_row(item), fill_rgb=COMP_FILL, height=26,
                          h=["left", "left", "right", "right", "center", "center", "center", "center", "center", "center", "left", "left"])
            r += len(crows)

    r += 1
    section_bar(ws, r, 1, 12, "关键词集中度")
    r += 1
    header_row(ws, r, ["产品", "口径", "结论", "来源", "说明", "", "", "", "", "", "", ""], fill_rgb=ORANGE)
    r += 1
    conc = data.get("concentration") or {}
    ckeys = ["product", "scope", "conclusion", "source", "notes"]
    if not has_rows(conc):
        missing_banner(ws, r, 1, 12, "关键词集中度", ctx.sources_checked(), section_note(conc))
        ctx.rec("③站内竞争情况", "关键词集中度", "missing", ctx.sources_checked())
        r += 1
    else:
        r = _write_data_rows(ws, r, section_rows(conc), ckeys, 12, row_height=24)
        ctx.rec("③站内竞争情况", "关键词集中度", section_status(conc, "filled"), _sources(ctx, conc))

    for img in data.get("images") or []:
        r += 1
        path = img.get("path") if isinstance(img, dict) else img
        cap = img.get("caption") if isinstance(img, dict) else ""
        if cap:
            apply(ws.cell(r, 1), value=cap, size=8, italic=True, color=NOTE, fill_rgb=GRAY_LT, border=False)
            merge(ws, f"A{r}", f"F{r}")
            r += 1
        add_image(ws, ctx.resolve_image(path), r, 1, max_w=640, max_h=300)
        r += 14

    setup_sheet(ws, ctx, tab_color=GREEN, freeze="A4")
    return ws


# ---------------------------------------------------------------------------
# top200 / ④ top100
# ---------------------------------------------------------------------------
def _listing_sheet(wb, ctx, title, purpose, columns, data, rec_sheet):
    ws = wb.create_sheet(title)
    n = len(columns)
    widths = [16] * n
    widths[0] = 10
    if n > 3:
        widths[3] = 28
    set_cols(ws, widths)
    title_bar(ws, 1, 1, min(n, 12), title)
    _note_row(ws, 2, min(n, 12), "保留栏目结构，不填写其他品类 listing 数据。如后续导入官方导出或 MCP 样本，按本表表头回填。")
    rows = section_rows(data)
    if not rows:
        missing_banner(ws, 3, 1, min(n, 12), purpose, ctx.sources_checked(), section_note(data))
        ctx.rec(rec_sheet, "listing 明细", "missing", ctx.sources_checked())
    else:
        apply(ws["A3"], value=f"已填入 {len(rows)} 条（仅输入中出现的行；未出现的字段为「源数据不足」）。",
              size=9, italic=True, color=NOTE, fill_rgb=GREEN_LT)
        merge(ws, "A3", f"{get_column_letter(min(n,12))}3")
        ctx.rec(rec_sheet, "listing 明细", section_status(data, "filled"), _sources(ctx, data))
    header_row(ws, 5, columns, fill_rgb=GRAY_HD, color=TEXT, height=24)
    if not rows:
        for i in range(6, 11):
            vals = [MISSING if i == 6 else ""] + [""] * (n - 1)
            write_row(ws, i, vals, fill_rgb=MISSING_FILL if i == 6 else GRAY_LT, height=20)
        remark(ws, 12, 1, min(n, 12), "当前不得用其他品类 listing 充数。", height=24)
    else:
        key_map = columns  # also accept english aliases via row_get fallbacks in a simple way
        aliases = {
            "序号": ["index", "seq", "序号"],
            "ASIN": ["asin", "ASIN"],
            "品牌": ["brand", "品牌"],
            "标题": ["title", "标题"],
            "图片": ["image", "图片"],
            "大类目": ["category", "大类目"],
            "大类BSR": ["bsr", "大类BSR"],
            "价格": ["price", "价格"],
            "评分": ["stars", "rating", "评分"],
            "评论数": ["reviews", "review_count", "评论数"],
            "月销量": ["monthly_units", "monthly_sales_units", "月销量"],
            "月销售额": ["monthly_revenue", "月销售额"],
            "上架时间": ["first_available", "launched_at", "上架时间"],
            "卖家": ["seller", "卖家"],
            "卖家类型": ["seller_type", "卖家类型"],
            "FBA费用": ["fba_fee", "FBA费用"],
            "评留评率": ["review_rate", "评留评率"],
            "备注": ["notes", "备注"],
            "价格带打标": ["price_band_tag", "价格带打标"],
            "容量/规格打标": ["spec_tag", "容量/规格打标"],
            "结构类型": ["structure", "结构类型"],
            "电池类型": ["battery", "电池类型"],
            "驱动形式": ["drive", "驱动形式"],
            "场景打标": ["scene_tag", "场景打标"],
            "是否自营": ["amazon_official", "是否自营"],
            "是否新品（近6个月）": ["is_new_6m", "是否新品（近6个月）"],
        }
        for i, item in enumerate(rows):
            if isinstance(item, (list, tuple)):
                vals = [cell_value(v) for v in (list(item) + [None] * n)[:n]]
            else:
                vals = []
                for col in columns:
                    keys = aliases.get(col, [col])
                    vals.append(cell_value(row_get(item, *keys)))
                if is_blank(vals[0]) and "序号" in columns:
                    vals[0] = i + 1
            write_row(ws, 6 + i, vals, fill_rgb=zebra(i), height=20)
        remark(ws, 6 + len(rows) + 1, 1, min(n, 12), "仅列出输入中的样本，不补齐到 200/100 行，也不把缺失销量写成 0。", height=24)
    setup_sheet(ws, ctx, tab_color=GRAY_HD, freeze="A6")
    return ws


def sheet_top200(wb, ctx: ReportContext):
    return _listing_sheet(wb, ctx, "top200数据", "关键词搜索或类目 TOP200 listing 明细",
                          D.TOP200_COLUMNS, ctx.data.get("top200") or {}, "top200数据")


def sheet_top100_tag(wb, ctx: ReportContext):
    data = ctx.data.get("top100_tags") or {}
    cols = list(D.TOP100_COLUMNS)
    extra = data.get("columns_extra") or []
    for c in extra:
        if c not in cols:
            cols.append(c)
    return _listing_sheet(wb, ctx, "④top100打标数据", "TOP100 样本打标明细（规格/场景/自营/新品等）",
                          cols, data, "④top100打标数据")


# ---------------------------------------------------------------------------
# ⑤ 市场大盘分析
# ---------------------------------------------------------------------------
def sheet_market_dashboard(wb, ctx: ReportContext):
    ws = wb.create_sheet("⑤市场大盘分析")
    set_cols(ws, [26, 28, 22, 18, 22, 40, 22, 22])
    title_bar(ws, 1, 1, 8, "⑤ 市场大盘分析（集中度 / 自营 / 新品 / 客单 / 评论）")
    _note_row(ws, 2, 8, "统计口径必须区分（类目 vs 关键词 vs 样本范围）。无月度序列时不要补 0。")
    data = ctx.data.get("market_dashboard") or {}
    section_bar(ws, 3, 1, 8, f"1. 集中度、自营占比、新品占比、客单价与评论（{ctx.product_label}）")
    header_row(ws, 4, ["指标", "统计口径（务必区分）", "数值", "单位", "来源", "原文/说明", "附图", ""], fill_rgb=ORANGE)
    keys = ["indicator", "scope", "value", "unit", "source", "notes", "image"]
    metrics = data.get("metrics") or data
    r = 5
    if not has_rows(metrics):
        missing_banner(ws, r, 1, 8, "大盘汇总指标", ctx.sources_checked(), section_note(metrics))
        ctx.rec("⑤市场大盘分析", "汇总指标", "missing", ctx.sources_checked())
        r += 1
    else:
        r = _write_data_rows(ws, r, section_rows(metrics), keys, 8, row_height=26)
        ctx.rec("⑤市场大盘分析", "汇总指标", section_status(metrics, "filled"), _sources(ctx, metrics))

    images = data.get("images") or []
    if images:
        r += 1
        section_bar(ws, r, 1, 8, "2. 对应截图")
        r += 1
        for img in images:
            path = img.get("path") if isinstance(img, dict) else img
            cap = img.get("caption") if isinstance(img, dict) else ""
            if cap:
                apply(ws.cell(r, 1), value=cap, size=8, italic=True, color=NOTE, fill_rgb=GRAY_LT)
                merge(ws, f"A{r}", f"H{r}")
                r += 1
            add_image(ws, ctx.resolve_image(path), r, 1)
            r += 14

    r += 1
    section_bar(ws, r, 1, 8, "3. 月度大盘序列与多维占比")
    r += 1
    monthly = data.get("monthly_series") or {}
    if not has_rows(monthly):
        missing_banner(ws, r, 1, 8, "月度大盘序列与多维销量/销售额/listing 占比",
                       ctx.sources_checked(), section_note(monthly) or "无时间序列时不得用 0 填空。")
        ctx.rec("⑤市场大盘分析", "月度序列与多维占比", "missing", ctx.sources_checked())
        r += 1
    else:
        header_row(ws, r, ["期间", "指标", "口径", "数值", "单位", "来源", "说明", ""], fill_rgb=ORANGE)
        r += 1
        r = _write_data_rows(ws, r, section_rows(monthly),
                             ["period", "indicator", "scope", "value", "unit", "source", "notes"], 8, row_height=22)
        ctx.rec("⑤市场大盘分析", "月度序列与多维占比", section_status(monthly, "filled"), _sources(ctx, monthly))

    comp = data.get("complementary_metrics") or {}
    if ctx.complementary_enabled or has_rows(comp):
        r += 1
        complementary_banner(ws, r, 1, 8, ctx.complementary_banner_text("大盘指标对照"))
        r += 1
        header_row(ws, r, ["产品", "指标", "数值", "口径", "来源", "说明", "附图", ""], fill_rgb=COMP_HD)
        r += 1
        if not has_rows(comp):
            write_row(ws, r, [ctx.complementary_label, MISSING, MISSING, MISSING, "", "", "", ""],
                      fill_rgb=MISSING_FILL, height=22)
            r += 1
        else:
            r = _write_data_rows(ws, r, section_rows(comp),
                                 ["product", "indicator", "value", "scope", "source", "notes", "image"],
                                 8, row_height=26, complementary=True)
        ctx.rec("⑤市场大盘分析", "互补大盘指标", section_status(comp, "filled" if has_rows(comp) else "missing"),
                _sources(ctx, comp))

    setup_sheet(ws, ctx, tab_color=GREEN, freeze="A5")
    return ws


# ---------------------------------------------------------------------------
# ⑥ 竞品分析
# ---------------------------------------------------------------------------
def sheet_competitors(wb, ctx: ReportContext):
    ws = wb.create_sheet("⑥竞品分析")
    set_cols(ws, [22, 28, 24, 28, 18, 22, 28, 16])
    title_bar(ws, 1, 1, 8, "⑥ 竞品分析（代表品牌 / 产品定性，可附 ASIN 矩阵）")
    _note_row(ws, 2, 8, "只列出输入中出现的品牌或 ASIN。没有矩阵时保留字段空表，不填入其他项目 listing。")
    data = ctx.data.get("competitors") or {}

    section_bar(ws, 3, 1, 8, "1. 代表品牌 / 产品（仅列出已提供的名称与数字）")
    header_row(ws, 4, ["产品类型", "代表品牌/产品", "价格或其他数字", "差评/痛点中出现的型号信息", "所在章节", "来源", "说明", ""], fill_rgb=ORANGE)
    brands = data.get("brands") or {}
    r = 5
    bkeys = ["product_type", "name", "price_or_metric", "pain_models", "section", "source", "notes"]
    if not has_rows(brands):
        missing_banner(ws, r, 1, 8, "代表品牌 / 产品定性卡", ctx.sources_checked(), section_note(brands))
        ctx.rec("⑥竞品分析", "代表品牌", "missing", ctx.sources_checked())
        r += 1
    else:
        r = _write_data_rows(ws, r, section_rows(brands), bkeys, 8, row_height=28)
        ctx.rec("⑥竞品分析", "代表品牌", section_status(brands, "filled"), _sources(ctx, brands))

    r += 1
    section_bar(ws, r, 1, 8, "2. ASIN 级竞品矩阵")
    r += 1
    matrix = data.get("asin_matrix") or {}
    fields = matrix.get("fields") or D.ASIN_MATRIX_FIELDS
    # layout: first column = field name, subsequent columns = competitors
    comps = section_rows(matrix)
    header_row(ws, r, ["字段"] + [f"竞品列{i}" for i in range(1, max(5, len(comps)) + 1)][:max(5, len(comps) or 5)],
               fill_rgb=GRAY_HD, color=TEXT, height=22)
    # rewrite header with ASIN/brand if present
    if comps:
        labels = []
        for i, c in enumerate(comps):
            lab = row_get(c, "label", "asin", "brand", "名称") or f"竞品列{i+1}"
            labels.append(lab)
        header_row(ws, r, ["字段"] + labels, fill_rgb=ORANGE, height=22)
    r += 1
    if not comps:
        missing_banner(ws, r, 1, 8, "ASIN 级竞品矩阵", ctx.sources_checked(),
                       section_note(matrix) or "保留字段行，不填入非本项目 listing。")
        for i, field in enumerate(fields):
            write_row(ws, r + 1 + i, [field] + [MISSING] + [""] * 6, fill_rgb=MISSING_FILL, height=18)
        r = r + 1 + len(fields)
        ctx.rec("⑥竞品分析", "ASIN 矩阵", "missing", ctx.sources_checked())
    else:
        aliases = {
            "ASIN": ["asin"], "品牌": ["brand"], "标题": ["title"], "价格": ["price"],
            "评分": ["stars", "rating"], "评论数": ["reviews", "review_count"],
            "大类BSR": ["bsr"], "上架时间": ["first_available", "launched_at"],
            "变体数": ["variation_count"], "月销量": ["monthly_units"],
            "主要卖点": ["selling_points"], "主要差评": ["pain_points"],
            "广告结构摘要": ["ad_structure"], "来源": ["source"],
        }
        for i, field in enumerate(fields):
            vals = [field]
            for c in comps:
                keys = aliases.get(field, [field])
                vals.append(cell_value(row_get(c, field, *keys)))
            write_row(ws, r + i, vals + [""] * 2, fill_rgb=zebra(i), height=20)
        r += len(fields)
        ctx.rec("⑥竞品分析", "ASIN 矩阵", section_status(matrix, "filled"), _sources(ctx, matrix))

    tiers = data.get("complementary_tiers") or {}
    if ctx.complementary_enabled or has_rows(tiers):
        r += 1
        complementary_banner(ws, r, 1, 8, ctx.complementary_banner_text("品牌梯队不得写入主体产品"))
        r += 1
        header_row(ws, r, ["梯队", "品牌", "价格带", "市场份额（注明口径）", "要点（摘录，非主体产品）", "来源", "", ""], fill_rgb=COMP_HD)
        r += 1
        if not has_rows(tiers):
            write_row(ws, r, [MISSING] * 6 + ["", ""], fill_rgb=MISSING_FILL, height=22)
            r += 1
        else:
            r = _write_data_rows(ws, r, section_rows(tiers),
                                 ["tier", "brand", "price_band", "share", "points", "source"],
                                 8, row_height=26, complementary=True)
        ctx.rec("⑥竞品分析", "互补品牌梯队", section_status(tiers, "filled" if has_rows(tiers) else "missing"),
                _sources(ctx, tiers))

    setup_sheet(ws, ctx, tab_color=GREEN, freeze="A5")
    return ws


# ---------------------------------------------------------------------------
# ⑦ QA & RV
# ---------------------------------------------------------------------------
def sheet_qa(wb, ctx: ReportContext):
    ws = wb.create_sheet("⑦QA&RV分析")
    set_cols(ws, [24, 40, 22, 28, 36, 22, 16, 16])
    title_bar(ws, 1, 1, 8, "⑦ QA & RV 分析（差评点 / 用户痛点 / 退货率）")
    _note_row(ws, 2, 8, "对策只转录已提供的机会点，不把改进方向写成已立项方案。退货率必须带对照口径。")
    data = ctx.data.get("qa_rv") or {}

    section_bar(ws, 3, 1, 8, f"1. 退货率（{ctx.product_zh}）")
    header_row(ws, 4, ["产品", "退货率", "对照", "来源", "原文", "", "", ""], fill_rgb=ORANGE)
    rates = data.get("return_rates") or {}
    r = 5
    if not has_rows(rates):
        missing_banner(ws, r, 1, 8, "退货率", ctx.sources_checked(), section_note(rates))
        ctx.rec("⑦QA&RV分析", "退货率", "missing", ctx.sources_checked())
        r += 1
    else:
        r = _write_data_rows(ws, r, section_rows(rates),
                             ["product", "return_rate", "benchmark", "source", "text"], 8, row_height=26)
        ctx.rec("⑦QA&RV分析", "退货率", section_status(rates, "filled"), _sources(ctx, rates))

    r += 1
    section_bar(ws, r, 1, 8, "2. 用户槽点 / 差评点")
    r += 1
    header_row(ws, r, ["产品类型", "用户槽点（差评点）", "问题归类（仅作编目，非源表原词）",
                       "问题背景 / 细节", "所列机会点（对照，非已立项方案）", "来源", "", ""], fill_rgb=ORANGE)
    r += 1
    pains = data.get("pain_points") or {}
    pkeys = ["product_type", "pain", "category", "context", "opportunity", "source"]
    if not has_rows(pains):
        missing_banner(ws, r, 1, 8, "用户槽点 / 差评点", ctx.sources_checked(), section_note(pains))
        ctx.rec("⑦QA&RV分析", "差评点", "missing", ctx.sources_checked())
        r += 1
    else:
        r = _write_data_rows(ws, r, section_rows(pains), pkeys, 8, row_height=32)
        ctx.rec("⑦QA&RV分析", "差评点", section_status(pains, "filled"), _sources(ctx, pains))

    r += 1
    section_bar(ws, r, 1, 8, "3. 用户痛点汇总口径")
    r += 1
    header_row(ws, r, ["核心痛点（汇总口径原文）", "来源", "", "", "", "", "", ""], fill_rgb=ORANGE)
    r += 1
    summary = data.get("summary_pains") or {}
    if not has_rows(summary):
        missing_banner(ws, r, 1, 8, "用户痛点汇总口径", ctx.sources_checked(), section_note(summary))
        ctx.rec("⑦QA&RV分析", "痛点汇总", "missing", ctx.sources_checked())
        r += 1
    else:
        r = _write_data_rows(ws, r, section_rows(summary), ["pain", "source"], 8, row_height=24)
        ctx.rec("⑦QA&RV分析", "痛点汇总", section_status(summary, "filled"), _sources(ctx, summary))

    r += 1
    section_bar(ws, r, 1, 8, "4. 代表性竞争对手 QA / 评论原图")
    r += 1
    images = data.get("images") or []
    if not images:
        missing_banner(ws, r, 1, 8, "QA / 评论原图", ctx.sources_checked())
        ctx.rec("⑦QA&RV分析", "QA/评论原图", "missing", ctx.sources_checked())
        r += 1
    else:
        for img in images:
            path = img.get("path") if isinstance(img, dict) else img
            cap = img.get("caption") if isinstance(img, dict) else ""
            if cap:
                apply(ws.cell(r, 1), value=cap, size=8, italic=True, color=NOTE, fill_rgb=GRAY_LT)
                merge(ws, f"A{r}", f"H{r}")
                r += 1
            add_image(ws, ctx.resolve_image(path), r, 1)
            r += 12
        ctx.rec("⑦QA&RV分析", "QA/评论原图", "filled", _sources(ctx, data))

    comp = data.get("complementary") or {}
    if ctx.complementary_enabled or has_rows(comp):
        r += 1
        complementary_banner(ws, r, 1, 8, ctx.complementary_banner_text("退货/差评对照"))
        r += 1
        header_row(ws, r, ["产品", "项目", "内容（原文摘录）", "来源", "", "", "", ""], fill_rgb=COMP_HD)
        r += 1
        if not has_rows(comp):
            write_row(ws, r, [ctx.complementary_label, MISSING, MISSING, "", "", "", "", ""],
                      fill_rgb=MISSING_FILL, height=22)
            r += 1
        else:
            r = _write_data_rows(ws, r, section_rows(comp), ["product", "item", "text", "source"],
                                 8, row_height=26, complementary=True)

    setup_sheet(ws, ctx, tab_color=GREEN, freeze="A5")
    return ws


# ---------------------------------------------------------------------------
# ⑧ 利润 / ⑨ ROI / ⑩ 供应商
# ---------------------------------------------------------------------------
def _field_table(ws, ctx, start, fields, provided, headers, keys, rec_sheet, rec_section, empty_hint):
    header_row(ws, start, headers, fill_rgb=ORANGE)
    provided_map = {}
    for row in section_rows(provided):
        if isinstance(row, dict):
            name = row.get("item") or row.get("field") or row.get("项目")
            if name:
                provided_map[str(name)] = row
        elif isinstance(row, (list, tuple)) and row:
            provided_map[str(row[0])] = row
    any_filled = False
    for i, field in enumerate(fields):
        row = provided_map.get(field)
        if row is None:
            vals = [field] + [MISSING] * (len(headers) - 1)
            fill = MISSING_FILL
        else:
            any_filled = True
            if isinstance(row, dict):
                vals = [field] + [cell_value(row_get(row, k)) for k in keys[1:]]
                if len(vals) < len(headers):
                    vals += [""] * (len(headers) - len(vals))
            else:
                vals = [cell_value(v) for v in (list(row) + [None] * len(headers))[:len(headers)]]
            fill = GREEN_LT if not any(is_blank(v) for v in vals[1:3]) else YELLOW_LT
        write_row(ws, start + 1 + i, vals[:len(headers)], fill_rgb=fill, height=22)
    end = start + 1 + len(fields)
    if not any_filled:
        ctx.rec(rec_sheet, rec_section, "missing", ctx.sources_checked(), empty_hint)
    else:
        st = "filled" if len(provided_map) >= len(fields) else "partial"
        ctx.rec(rec_sheet, rec_section, st, _sources(ctx, provided))
    return end


def sheet_profit(wb, ctx: ReportContext):
    ws = wb.create_sheet("⑧单品利润测算")
    set_cols(ws, [28, 18, 16, 16, 40, 22, 22, 16])
    title_bar(ws, 1, 1, 8, "⑧ 单品利润测算")
    _note_row(ws, 2, 8, "保留利润测算主要栏目（售价、采购、头程、FBA、佣金、广告、退款、毛利等）。其他项目的经验比例不得沿用为本项目假设。")
    data = ctx.data.get("profit") or {}
    if not has_rows(data):
        missing_banner(ws, 3, 1, 8, "单品利润测算全部输入（采购成本、头程、FBA、佣金、广告、退款、汇率等）",
                       ctx.sources_checked(), section_note(data) or "仅有售价带或退货率时，不能直接换算为本表金额。")
    else:
        apply(ws["A3"], value="已按输入回填能对应的科目；未给出的科目保持「源数据不足」，不把缺失写成 0。",
              size=9, italic=True, color=NOTE, fill_rgb=YELLOW_LT)
        merge(ws, "A3", "H3")
    section_bar(ws, 5, 1, 8, "测算栏目")
    end = _field_table(
        ws, ctx, 6, D.PROFIT_FIELDS, data,
        ["项目", "数值", "单位", "占比（售价）", "参考区间（仅当输入提供；非模板经验值）", "来源/状态", "备注", ""],
        ["item", "value", "unit", "pct_of_price", "hint", "source", "notes"],
        "⑧单品利润测算", "整表", "无成本结构。",
    )
    remark(ws, end, 1, 8,
           "不得把其他品类工作簿中的灰色参考比例转写为本项目假设。毛利/净利仅在输入已给出或已声明口径时填写。",
           height=32)
    setup_sheet(ws, ctx, tab_color=GRAY_HD, freeze="A7")
    return ws


def sheet_roi(wb, ctx: ReportContext):
    ws = wb.create_sheet("⑨项目ROI核算")
    set_cols(ws, [28, 22, 16, 36, 16, 22, 16, 16])
    title_bar(ws, 1, 1, 8, "⑨ 项目 ROI 核算")
    _note_row(ws, 2, 8, "只保留一张汇总表，不按其他品类的 SKU 拆分表名或沿用其数字。")
    data = ctx.data.get("roi") or {}
    if not has_rows(data):
        missing_banner(ws, 3, 1, 8, "项目 ROI（首单数量、采购预算、广告预算、预期回款与 ROI）",
                       ctx.sources_checked(), section_note(data))
    _field_table(
        ws, ctx, 5, D.ROI_FIELDS, data,
        ["项目", "数值", "单位", "说明", "状态", "来源", "", ""],
        ["item", "value", "unit", "notes", "status", "source"],
        "⑨项目ROI核算", "整表", "无资金预算与收益测算。",
    )
    remark(ws, 5 + 1 + len(D.ROI_FIELDS) + 1, 1, 8,
           "互补品类关于「ROI 极差/极好」的定性判断不得写入本页作为本项目 ROI。", height=28)
    setup_sheet(ws, ctx, tab_color=GRAY_HD)
    return ws


def sheet_supplier(wb, ctx: ReportContext):
    ws = wb.create_sheet("⑩供应商初步审查表")
    set_cols(ws, [8, 14, 32, 32, 36, 16, 16, 16])
    title_bar(ws, 1, 1, 8, "⑩ 供应商初步审查表")
    _note_row(ws, 2, 8, "1688 价格截图（见⑰）不能替代本表尽调。")
    data = ctx.data.get("suppliers") or {}
    if not has_rows(data):
        missing_banner(ws, 3, 1, 8, "供应商尽调全部字段（工厂名称、面积、销售额、认证、产能、账期、客户等）",
                       ctx.sources_checked(), section_note(data))
    header_row(ws, 5, ["序号", "模块", "审查项", "填写（当前）", "源表线索（非审查结论）", "状态", "", ""], fill_rgb=ORANGE)
    provided = {}
    for row in section_rows(data):
        if isinstance(row, dict):
            key = row.get("item") or row.get("审查项") or row.get("seq") or row.get("序号")
            if key:
                provided[str(key)] = row
    any_filled = False
    for i, (seq, module, item) in enumerate(D.SUPPLIER_ITEMS):
        row = provided.get(item) or provided.get(seq)
        if row is None:
            vals = [seq, module, item, MISSING, "", "源数据不足", "", ""]
            fill = MISSING_FILL
        else:
            any_filled = True
            vals = [
                seq, module, item,
                cell_value(row_get(row, "value", "填写（当前）")),
                cell_value(row_get(row, "clue", "源表线索（非审查结论）", "notes"), default=""),
                cell_value(row_get(row, "status", "状态"), default="已填写"),
                "", "",
            ]
            fill = GREEN_LT
        write_row(ws, 6 + i, vals, fill_rgb=fill, height=24)
    ctx.rec("⑩供应商初步审查表", "整表", "filled" if any_filled and len(provided) >= len(D.SUPPLIER_ITEMS)
            else ("partial" if any_filled else "missing"), _sources(ctx, data) if any_filled else ctx.sources_checked())
    remark(ws, 19, 1, 8, "⑰ 中的 1688 链接仅作为价格卡来源时，不能视为已完成供应商审查。", height=28)
    setup_sheet(ws, ctx, tab_color=GRAY_HD)
    return ws


# ---------------------------------------------------------------------------
# ⑪ 规格书 / ⑫ 立项 / ⑬ 上市 / ⑭ 合规
# ---------------------------------------------------------------------------
def _type_matrix(ws, ctx, title_row_headers, fields, rows, start_row, rec_sheet, rec_filled, rec_missing):
    n_types = max(1, len(title_row_headers) - 2)  # field + types + source
    provided = {}
    for row in rows:
        if isinstance(row, dict):
            key = row.get("field") or row.get("规格书字段") or row.get("栏目")
            if key:
                provided[str(key)] = row
        elif isinstance(row, (list, tuple)) and row:
            provided[str(row[0])] = row
    any_filled = False
    missing_all = 0
    for i, field in enumerate(fields):
        row = provided.get(field)
        if row is None:
            vals = [field] + [MISSING] * n_types + ([MISSING] if (len(title_row_headers) - 1 - n_types) else [])
            if len(vals) < len(title_row_headers):
                vals += [MISSING] * (len(title_row_headers) - len(vals))
            fill = MISSING_FILL
            missing_all += 1
        else:
            any_filled = True
            if isinstance(row, dict):
                values = row.get("values")
                if values is None:
                    values = [row.get(h) for h in title_row_headers[1:-1]]
                src = row.get("source") or row.get("来源/状态") or ""
                cell_vals = [cell_value(v) for v in list(values)]
                while len(cell_vals) < n_types:
                    cell_vals.append(MISSING)
                vals = [field] + cell_vals[:n_types] + [cell_value(src) if src else MISSING]
            else:
                vals = [cell_value(v) for v in (list(row) + [None] * len(title_row_headers))[:len(title_row_headers)]]
            if all(("源数据不足" in str(v) or is_blank(v) or v == MISSING) for v in vals[1:1 + n_types]):
                fill = MISSING_FILL
                missing_all += 1
            else:
                fill = zebra(i)
        write_row(ws, start_row + i, vals[:len(title_row_headers)], fill_rgb=fill, height=40)
    if not any_filled:
        ctx.rec(rec_sheet, rec_missing, "missing", ctx.sources_checked())
        status = "missing"
    elif missing_all == len(fields):
        ctx.rec(rec_sheet, rec_missing, "missing", ctx.sources_checked())
        status = "missing"
    elif missing_all:
        ctx.rec(rec_sheet, rec_filled, "partial", ctx.sources_checked())
        status = "partial"
    else:
        ctx.rec(rec_sheet, rec_filled, "filled", ctx.sources_checked())
        status = "filled"
    return start_row + len(fields), status


def sheet_spec(wb, ctx: ReportContext):
    ws = wb.create_sheet("⑪产品规格书")
    set_cols(ws, [22, 36, 36, 36, 36, 24, 18, 18])
    data = ctx.data.get("spec") or {}
    types = data.get("product_types") or []
    if not types:
        types = ["类型1", "类型2", "类型3", "类型4"]
    headers = ["规格书字段"] + list(types) + ["来源/状态"]
    n = len(headers)
    span = max(6, n)
    title_bar(ws, 1, 1, span, "⑪ 产品规格书（按已提供的产品类型汇总，非已冻结的量产规格）")
    _note_row(ws, 2, span, "同一参数在「卖点」与「差评」中可能并存。规格书不得把差评数字当成官方规格，除非输入已注明口径。")
    header_row(ws, 3, headers, fill_rgb=ORANGE, height=48)
    fields = data.get("fields") or D.SPEC_FIELDS
    end, _ = _type_matrix(ws, ctx, headers, fields, section_rows(data), 4,
                          "⑪产品规格书", "规格字段", "规格字段")
    remark(ws, end, 1, span, "未给出的字段保持「源数据不足」。不要用互补品类参数填充本表主体列。", height=28)
    setup_sheet(ws, ctx, tab_color=GREEN, freeze="A4")
    return ws


def sheet_approval(wb, ctx: ReportContext):
    ws = wb.create_sheet("⑫产品立项表")
    set_cols(ws, [16, 18, 22, 50, 16, 16, 16, 16])
    title_bar(ws, 1, 1, 8, f"⑫ 产品立项表（{ctx.product_zh}）")
    _note_row(ws, 2, 8, "仅填入已有定性结论；预算与签批未提供时为「源数据不足」。建议立项结论的转录不等于正式批复。")
    data = ctx.data.get("approval") or {}
    header_row(ws, 3, ["字段", "内容", "", "", "", "", "", ""], fill_rgb=ORANGE)
    merge(ws, "B3", "H3")
    meta_rows = section_rows(data.get("meta_fields")) if isinstance(data.get("meta_fields"), (dict, list)) else []
    meta_map = {}
    for row in meta_rows:
        if isinstance(row, dict):
            meta_map[row.get("field") or row.get("字段")] = row.get("value") or row.get("内容")
        elif isinstance(row, (list, tuple)) and row:
            meta_map[row[0]] = row[1] if len(row) > 1 else None
    # also accept flat dict
    if isinstance(data.get("meta_fields"), dict) and not meta_rows:
        meta_map.update(data["meta_fields"])
    defaults = {
        "项目名称": ctx.product_label,
        "申请日期": ctx.date_label if ctx.report_date else None,
        "目标站点": ctx.marketplace,
    }
    r = 4
    filled_meta = 0
    for i, field in enumerate(D.APPROVAL_META_FIELDS):
        val = meta_map.get(field, defaults.get(field))
        if not is_blank(val):
            filled_meta += 1
        write_row(ws, r + i, [field, cell_value(val), "", "", "", "", "", ""],
                  fill_rgb=WHITE if not is_blank(val) else MISSING_FILL, height=22)
        merge(ws, f"B{r+i}", f"H{r+i}")
    r = r + len(D.APPROVAL_META_FIELDS) + 1
    section_bar(ws, r, 1, 8, "评估项目与要点")
    r += 1
    header_row(ws, r, ["项目", "要点", "描述（只写已有内容）", "状态", "", "", "", ""], fill_rgb=ORANGE)
    r += 1
    ev_map = {}
    for row in section_rows(data.get("evaluations")):
        if isinstance(row, dict):
            ev_map[row.get("item") or row.get("项目")] = row
        elif isinstance(row, (list, tuple)) and row:
            ev_map[row[0]] = row
    ev_filled = 0
    for i, item in enumerate(D.APPROVAL_EVAL_ITEMS):
        row = ev_map.get(item)
        if row is None:
            vals = [item, MISSING, MISSING, "源数据不足", "", "", "", ""]
            fill = MISSING_FILL
        else:
            ev_filled += 1
            if isinstance(row, dict):
                vals = [item, cell_value(row_get(row, "point", "要点")),
                        cell_value(row_get(row, "text", "描述（只写已有内容）", "description")),
                        cell_value(row_get(row, "status"), default="已填写"), "", "", "", ""]
            else:
                vals = [cell_value(v) for v in (list(row) + [None] * 8)[:8]]
            fill = YELLOW_LT
        write_row(ws, r + i, vals, fill_rgb=fill, height=28)
    r = r + len(D.APPROVAL_EVAL_ITEMS) + 1
    section_bar(ws, r, 1, 8, "会签（模板保留；未提供则均未签署）")
    r += 1
    header_row(ws, r, ["角色", "同意/驳回", "意见与签名", "日期", "", "", "", ""], fill_rgb=ORANGE)
    r += 1
    sg_map = {}
    for row in section_rows(data.get("signoffs")):
        if isinstance(row, dict):
            sg_map[row.get("role") or row.get("角色")] = row
        elif isinstance(row, (list, tuple)) and row:
            sg_map[row[0]] = row
    for i, role in enumerate(D.APPROVAL_ROLES):
        row = sg_map.get(role)
        if row is None:
            vals = [role, MISSING, MISSING, MISSING, "", "", "", ""]
            fill = MISSING_FILL
        else:
            if isinstance(row, dict):
                vals = [role, cell_value(row_get(row, "decision")), cell_value(row_get(row, "comment")),
                        cell_value(row_get(row, "date")), "", "", "", ""]
            else:
                vals = [cell_value(v) for v in (list(row) + [None] * 8)[:8]]
            fill = GREEN_LT
        write_row(ws, r + i, vals, fill_rgb=fill, height=22)
    st = "filled" if ev_filled and filled_meta else ("partial" if ev_filled or filled_meta else "missing")
    ctx.rec("⑫产品立项表", "评估与会签", st, _sources(ctx, data) if st != "missing" else ctx.sources_checked())
    setup_sheet(ws, ctx, tab_color=GREEN)
    return ws


def sheet_launch(wb, ctx: ReportContext):
    ws = wb.create_sheet("⑬产品上市时间")
    months = D.LAUNCH_MONTHS
    widths = {1: 28, 2: 16, 3: 10, 4: 12}
    for i in range(5, 45):
        widths[i] = 3.6
    set_cols(ws, widths)
    title_bar(ws, 1, 1, 20, "⑬ 产品上市时间（排期表结构保留）")
    _note_row(ws, 2, 20, "3–12 月周粒度排期。不得把销售季节性高峰编造成已定计划。无节点时整表「源数据不足」。")
    data = ctx.data.get("launch") or {}
    tasks = data.get("weeks") or data.get("tasks") or []
    if not tasks:
        missing_banner(ws, 3, 1, 20, "产品开发与上市周排期（选品、立项、打样、测试、封样、下单、出货、入仓、上架）",
                       ctx.sources_checked(), section_note(data) or "未填写任何周次任务，避免把季节性高峰写成已定计划。")
        ctx.rec("⑬产品上市时间", "整表排期", "missing", ctx.sources_checked())
    else:
        ctx.rec("⑬产品上市时间", "整表排期", "partial" if data.get("status") == "partial" else "filled",
                _sources(ctx, data))

    apply(ws["A5"], value="产品名称", size=9, bold=True, fill_rgb=ORANGE, color=WHITE, h="center")
    apply(ws["B5"], value="产品定位", size=9, bold=True, fill_rgb=ORANGE, color=WHITE, h="center")
    apply(ws["C5"], value="优先级", size=9, bold=True, fill_rgb=ORANGE, color=WHITE, h="center")
    apply(ws["D5"], value="开发模式", size=9, bold=True, fill_rgb=ORANGE, color=WHITE, h="center")
    col = 5
    week_no = D.LAUNCH_START_WEEK
    week_cols = {}
    for month, n in months:
        merge(ws, f"{get_column_letter(col)}5", f"{get_column_letter(col + n - 1)}5")
        apply(ws.cell(5, col), value=month, size=9, bold=True, fill_rgb=GREEN_DK, color=WHITE, h="center")
        for k in range(n):
            apply(ws.cell(5, col + k), fill_rgb=GREEN_DK)
            label = f"W{week_no}"
            apply(ws.cell(6, col + k), value=label, size=7, bold=True, fill_rgb=GREEN_LT, h="center")
            week_cols[label] = col + k
            week_no += 1
        col += n
    for c in range(1, 5):
        apply(ws.cell(6, c), value="", fill_rgb=GREEN_LT)
    set_row(ws, 5, 18); set_row(ws, 6, 16)

    name = data.get("product_name") or ctx.product_zh
    pos = data.get("positioning")
    pri = data.get("priority")
    mode = data.get("dev_mode")
    empty = not tasks
    fill_meta = MISSING_FILL if empty else WHITE
    apply(ws["A7"], value=cell_value(name), size=9, fill_rgb=fill_meta)
    apply(ws["B7"], value=cell_value(pos), size=9, fill_rgb=MISSING_FILL if is_blank(pos) else WHITE, h="center")
    apply(ws["C7"], value=cell_value(pri), size=9, fill_rgb=MISSING_FILL if is_blank(pri) else WHITE, h="center")
    apply(ws["D7"], value=cell_value(mode), size=9, fill_rgb=MISSING_FILL if is_blank(mode) else WHITE, h="center")
    for c in range(5, 45):
        apply(ws.cell(7, c), value="", fill_rgb=MISSING_FILL if empty else WHITE)
    for task in tasks:
        if isinstance(task, dict):
            w = task.get("week")
            text = task.get("task") or task.get("text") or ""
            col_i = week_cols.get(str(w))
            if col_i and text:
                apply(ws.cell(7, col_i), value=text, size=7, fill_rgb=GREEN_LT, h="center")
    set_row(ws, 7, 22)
    season = data.get("seasonality_note") or "季节性背景（不是排期）仅在输入提供时注释。上表未填任务不得视为计划。"
    remark(ws, 9, 1, 20, season, height=40)
    setup_sheet(ws, ctx, tab_color=GRAY_HD, freeze="E7", paper="A3")
    return ws


def sheet_compliance(wb, ctx: ReportContext):
    ws = wb.create_sheet("⑭合规排查（专利检索）")
    set_cols(ws, [8, 22, 40, 22, 22, 14, 16, 16])
    title_bar(ws, 1, 1, 8, "⑭ 合规排查（认证清单 + 专利检索栏）")
    _note_row(ws, 2, 8, "认证清单与专利检索分列。无智慧芽/PatSnap 或官方专利报告时，专利栏必须标「源数据不足」，不得编造检索结果。")
    data = ctx.data.get("compliance") or {}

    section_bar(ws, 3, 1, 8, f"1. 认证与合规要求（{ctx.product_zh}）")
    header_row(ws, 4, ["序号", "要求", "说明 / 子项", "适用备注", "来源", "状态", "", ""], fill_rgb=ORANGE)
    certs = section_rows(data.get("certs"))
    r = 5
    if not certs:
        missing_banner(ws, r, 1, 8, "认证与合规要求", ctx.sources_checked(), section_note(data.get("certs")))
        ctx.rec("⑭合规排查（专利检索）", "认证清单", "missing", ctx.sources_checked())
        r += 1
    else:
        for i, row in enumerate(certs):
            vals = _row_values(row, ["seq", "requirement", "detail", "applicability", "source", "status"], 8)
            if vals[0] == MISSING:
                vals[0] = i + 1
            write_row(ws, r + i, vals, fill_rgb=zebra(i), height=24)
        r += len(certs)
        ctx.rec("⑭合规排查（专利检索）", "认证清单", "filled", _sources(ctx, data.get("certs")))

    r += 1
    section_bar(ws, r, 1, 8, "2. 专利检索（外观 / 发明）")
    r += 1
    patents = data.get("patents") or {}
    header_row(ws, r, ["序号", "专利号 / 公开号", "标题", "申请人", "法律状态", "摘要/备注", "来源", ""], fill_rgb=ORANGE)
    r += 1
    prows = section_rows(patents)
    if not prows:
        missing_banner(ws, r, 1, 8, "专利检索（外观 / 发明）", ctx.sources_checked(),
                       section_note(patents) or "等待 PatSnap / 智慧芽官方报告或已连接的 MCP。")
        ctx.rec("⑭合规排查（专利检索）", "专利检索", "missing", ctx.sources_checked())
        r += 1
    else:
        for i, row in enumerate(prows):
            vals = _row_values(row, ["seq", "patent_no", "title", "applicant", "legal_status", "notes", "source"], 8)
            if vals[0] == MISSING:
                vals[0] = i + 1
            write_row(ws, r + i, vals, fill_rgb=zebra(i), height=24)
        r += len(prows)
        ctx.rec("⑭合规排查（专利检索）", "专利检索", section_status(patents, "filled"), _sources(ctx, patents))

    comp = data.get("complementary_certs") or {}
    if ctx.complementary_enabled or has_rows(comp):
        r += 1
        complementary_banner(ws, r, 1, 8, ctx.complementary_banner_text("认证标准号不得混用"))
        r += 1
        header_row(ws, r, ["序号", "要求", "说明", "来源", "", "", "", ""], fill_rgb=COMP_HD)
        r += 1
        if not has_rows(comp):
            write_row(ws, r, [MISSING, MISSING, MISSING, "", "", "", "", ""], fill_rgb=MISSING_FILL, height=22)
            r += 1
        else:
            r = _write_data_rows(ws, r, section_rows(comp),
                                 ["seq", "requirement", "detail", "source"], 8, row_height=24, complementary=True)
        ctx.rec("⑭合规排查（专利检索）", "互补认证", section_status(comp, "filled" if has_rows(comp) else "missing"),
                _sources(ctx, comp))

    setup_sheet(ws, ctx, tab_color=GREEN, freeze="A5")
    return ws


# ---------------------------------------------------------------------------
# ⑮–⑱
# ---------------------------------------------------------------------------
def sheet_product_types(wb, ctx: ReportContext):
    ws = wb.create_sheet("⑮产品类型拆解")
    data = ctx.data.get("product_types") or {}
    types = data.get("types") or data.get("product_types") or []
    if not types:
        types = ["类型1", "类型2", "类型3", "类型4"]
    headers = ["栏目"] + list(types) + ["来源"]
    span = len(headers)
    set_cols(ws, [18] + [36] * (span - 2) + [22])
    title_bar(ws, 1, 1, span, "⑮ 产品类型拆解")
    _note_row(ws, 2, span, "按产品类型分列场景 / 人群 / 卖点 / 图片。类型名称来自输入；未提供则保留占位列并标「源数据不足」。")
    header_row(ws, 3, headers, fill_rgb=ORANGE, height=28)
    fields = data.get("fields") or D.PRODUCT_TYPE_FIELDS
    end, st = _type_matrix(ws, ctx, headers, fields, section_rows(data), 4,
                           "⑮产品类型拆解", "类型拆解", "类型拆解")
    images = data.get("images") or []
    r = end + 1
    for img in images:
        path = img.get("path") if isinstance(img, dict) else img
        cap = img.get("caption") if isinstance(img, dict) else ""
        col = img.get("col", 2) if isinstance(img, dict) else 2
        if cap:
            apply(ws.cell(r, col), value=cap, size=8, italic=True, color=NOTE, fill_rgb=GRAY_LT)
            r += 1
        add_image(ws, ctx.resolve_image(path), r, col, max_w=280, max_h=200)
        r += 10
    remark(ws, r, 1, span, "图片仅嵌入输入中给出且文件存在的路径；缺失图片不得用其他品类照片替代。", height=24)
    setup_sheet(ws, ctx, tab_color=BLUE_HD, freeze="A4")
    return ws


def sheet_params(wb, ctx: ReportContext):
    ws = wb.create_sheet("⑯参数配置调研")
    set_cols(ws, [22, 36, 36, 36, 36, 22])
    title_bar(ws, 1, 1, 6, "⑯ 参数配置调研")
    _note_row(ws, 2, 6, "主体产品与互补品类分栏。不得用互补品类参数填充主体列。")
    data = ctx.data.get("params") or {}
    primary = data.get("primary") or data
    types = (primary.get("types") if isinstance(primary, dict) else None) or data.get("types") or []
    if not types:
        types = ["类型1", "类型2", "类型3", "类型4"]
    headers = ["参数项"] + list(types) + (["来源"] if "来源" not in types else [])
    # if types already include 来源, don't double
    if headers[-1] != "来源":
        pass
    else:
        headers = ["参数项"] + list(types)
    span = len(headers)
    header_row(ws, 4, headers, fill_rgb=ORANGE, height=28)
    fields = (primary.get("fields") if isinstance(primary, dict) else None) or data.get("fields")
    rows = section_rows(primary)
    # If rows already contain field names, use those order; else use fields list
    field_list = fields or [row_get(r, "field", "参数项") or (r[0] if isinstance(r, (list, tuple)) and r else f"参数{i+1}")
                            for i, r in enumerate(rows)]
    if not field_list:
        field_list = ["载重", "电池/续航", "电机/驱动", "轮胎/地形", "尺寸/折叠", "防护等级", "其他关键参数"]
    end, st = _type_matrix(ws, ctx, headers, field_list, rows, 5,
                           "⑯参数配置调研", "主体参数", "主体参数")
    r = end + 1
    for block in data.get("complementary_sections") or []:
        if not ctx.complementary_enabled and not section_rows(block):
            continue
        r += 1
        title = block.get("title") if isinstance(block, dict) else "互补参数"
        complementary_banner(ws, r, 1, 6, ctx.complementary_banner_text(title or ""))
        r += 1
        bheaders = block.get("headers") if isinstance(block, dict) else ["参数项", "主流配置", "说明", "来源", "", ""]
        header_row(ws, r, bheaders, fill_rgb=COMP_HD)
        r += 1
        brows = section_rows(block)
        if not brows:
            write_row(ws, r, [MISSING] + [""] * (len(bheaders) - 1), fill_rgb=MISSING_FILL, height=22)
            r += 1
        else:
            # use header keys if rows are dicts
            keys = block.get("keys") if isinstance(block, dict) else None
            if not keys:
                keys = ["field", "value", "notes", "source"]
            r = _write_data_rows(ws, r, brows, keys, len(bheaders), row_height=24, complementary=True)
        ctx.rec("⑯参数配置调研", title or "互补参数", "filled" if brows else "missing", _sources(ctx, block))
    if ctx.complementary_enabled and not data.get("complementary_sections"):
        complementary_banner(ws, r, 1, 6, ctx.complementary_banner_text("参数配置"))
        r += 1
        missing_banner(ws, r, 1, 6, "互补品类参数配置", ctx.sources_checked())
        r += 1
    setup_sheet(ws, ctx, tab_color=BLUE_HD, freeze="A5")
    return ws


def sheet_price(wb, ctx: ReportContext):
    ws = wb.create_sheet("⑰价格与1688供货")
    set_cols(ws, [22, 36, 22, 22, 28, 28])
    title_bar(ws, 1, 1, 6, "⑰ 价格与 1688 供货")
    _note_row(ws, 2, 6, "价格带必须带口径。1688 截图内单价以图片为准，正文不二次读图填数；不能替代⑩供应商审查。")
    data = ctx.data.get("price_1688") or {}
    r = 3
    section_bar(ws, r, 1, 6, "1. 价格带")
    r += 1
    header_row(ws, r, ["细分", "价格区间（按源文符号）", "品类 / 口径", "来源", "说明", ""], fill_rgb=ORANGE)
    r += 1
    bands = data.get("price_bands") or {}
    if not has_rows(bands):
        missing_banner(ws, r, 1, 6, "价格带", ctx.sources_checked(), section_note(bands))
        ctx.rec("⑰价格与1688供货", "价格带", "missing", ctx.sources_checked())
        r += 1
    else:
        r = _write_data_rows(ws, r, section_rows(bands),
                             ["segment", "range", "category", "source", "notes"], 6, row_height=24)
        ctx.rec("⑰价格与1688供货", "价格带", "filled", _sources(ctx, bands))

    r += 1
    section_bar(ws, r, 1, 6, "2. 空白价格带 / 机会价位")
    r += 1
    header_row(ws, r, ["细分", "价格区间（按源文符号）", "品类 / 口径", "来源", "说明", ""], fill_rgb=ORANGE)
    r += 1
    gaps = data.get("gap_bands") or {}
    if not has_rows(gaps):
        missing_banner(ws, r, 1, 6, "空白价格带 / 机会价位", ctx.sources_checked(), section_note(gaps))
        ctx.rec("⑰价格与1688供货", "空白价位", "missing", ctx.sources_checked())
        r += 1
    else:
        r = _write_data_rows(ws, r, section_rows(gaps),
                             ["segment", "range", "category", "source", "notes"], 6, row_height=24)
        ctx.rec("⑰价格与1688供货", "空白价位", "filled", _sources(ctx, gaps))

    r += 1
    section_bar(ws, r, 1, 6, "3. 价格相关机会描述")
    r += 1
    header_row(ws, r, ["机会描述", "价格带", "补充", "所在产品类型", "来源", ""], fill_rgb=ORANGE)
    r += 1
    opps = data.get("opportunities") or {}
    if not has_rows(opps):
        missing_banner(ws, r, 1, 6, "价格相关机会描述", ctx.sources_checked())
        r += 1
    else:
        r = _write_data_rows(ws, r, section_rows(opps),
                             ["description", "price_band", "extra", "product_type", "source"], 6, row_height=26)

    r += 1
    section_bar(ws, r, 1, 6, "4. 1688 供货卡（链接与截图，非工厂尽调）")
    r += 1
    offers = data.get("offers_1688") or {}
    header_row(ws, r, ["标题", "链接", "价格说明（不得二次读图填数）", "店铺/备注", "来源", ""], fill_rgb=ORANGE)
    r += 1
    if not has_rows(offers):
        missing_banner(ws, r, 1, 6, "1688 供货卡", ctx.sources_checked(), section_note(offers))
        ctx.rec("⑰价格与1688供货", "1688 供货", "missing", ctx.sources_checked())
        r += 1
    else:
        r = _write_data_rows(ws, r, section_rows(offers),
                             ["title", "url", "price_note", "shop", "source"], 6, row_height=26)
        ctx.rec("⑰价格与1688供货", "1688 供货", "filled", _sources(ctx, offers))
        for off in section_rows(offers):
            img = off.get("image") if isinstance(off, dict) else None
            if img:
                add_image(ws, ctx.resolve_image(img), r, 1, max_w=360, max_h=220)
                r += 12

    comp = data.get("complementary") or {}
    if ctx.complementary_enabled or has_rows(comp):
        r += 1
        complementary_banner(ws, r, 1, 6, ctx.complementary_banner_text("价格带对照"))
        r += 1
        header_row(ws, r, ["产品", "类型", "价格带", "说明", "来源", ""], fill_rgb=COMP_HD)
        r += 1
        if not has_rows(comp):
            write_row(ws, r, [ctx.complementary_label, MISSING, MISSING, "", "", ""], fill_rgb=MISSING_FILL, height=22)
            r += 1
        else:
            r = _write_data_rows(ws, r, section_rows(comp),
                                 ["product", "type", "price_band", "notes", "source"],
                                 6, row_height=24, complementary=True)
        ctx.rec("⑰价格与1688供货", "互补价格带", section_status(comp, "filled" if has_rows(comp) else "missing"),
                _sources(ctx, comp))
    setup_sheet(ws, ctx, tab_color=BLUE_HD, freeze="A5")
    return ws


def sheet_opportunity(wb, ctx: ReportContext):
    ws = wb.create_sheet("⑱机会点与空白市场")
    set_cols(ws, [22, 40, 36, 22, 22, 22])
    title_bar(ws, 1, 1, 6, "⑱ 机会点与空白市场")
    _note_row(ws, 2, 6, "机会点是调研结论转录，不是已批准的产品方案。互补品类机会单独分栏。")
    data = ctx.data.get("opportunities") or {}
    r = 3
    section_bar(ws, r, 1, 6, "1. 分类型机会点")
    r += 1
    header_row(ws, r, ["产品类型", "机会点", "细节", "来源", "备注", ""], fill_rgb=ORANGE)
    r += 1
    by_type = data.get("by_type") or {}
    if not has_rows(by_type):
        missing_banner(ws, r, 1, 6, "分类型机会点", ctx.sources_checked(), section_note(by_type))
        ctx.rec("⑱机会点与空白市场", "分类型机会点", "missing", ctx.sources_checked())
        r += 1
    else:
        r = _write_data_rows(ws, r, section_rows(by_type),
                             ["product_type", "opportunity", "detail", "source", "notes"], 6, row_height=32)
        ctx.rec("⑱机会点与空白市场", "分类型机会点", "filled", _sources(ctx, by_type))

    r += 1
    section_bar(ws, r, 1, 6, "2. 细分市场 / 空白方向")
    r += 1
    header_row(ws, r, ["细分方向", "描述", "来源", "备注", "", ""], fill_rgb=ORANGE)
    r += 1
    segs = data.get("segments") or {}
    if not has_rows(segs):
        missing_banner(ws, r, 1, 6, "细分市场 / 空白方向", ctx.sources_checked(), section_note(segs))
        ctx.rec("⑱机会点与空白市场", "细分市场", "missing", ctx.sources_checked())
        r += 1
    else:
        r = _write_data_rows(ws, r, section_rows(segs),
                             ["segment", "description", "source", "notes"], 6, row_height=28)
        ctx.rec("⑱机会点与空白市场", "细分市场", "filled", _sources(ctx, segs))

    comp = data.get("complementary") or {}
    if ctx.complementary_enabled or has_rows(comp):
        r += 1
        complementary_banner(ws, r, 1, 6, ctx.complementary_banner_text("机会点对照"))
        r += 1
        header_row(ws, r, ["产品", "机会点", "说明", "来源", "", ""], fill_rgb=COMP_HD)
        r += 1
        if not has_rows(comp):
            write_row(ws, r, [ctx.complementary_label, MISSING, "", "", "", ""], fill_rgb=MISSING_FILL, height=22)
            r += 1
        else:
            r = _write_data_rows(ws, r, section_rows(comp),
                                 ["product", "opportunity", "notes", "source"], 6, row_height=26, complementary=True)
        ctx.rec("⑱机会点与空白市场", "互补机会点", section_status(comp, "filled" if has_rows(comp) else "missing"),
                _sources(ctx, comp))
    setup_sheet(ws, ctx, tab_color=BLUE_HD, freeze="A5")
    return ws


# ---------------------------------------------------------------------------
# ⑲ 对照 / ⑳ SOP / ㉑ 清单 / ㉒ VOC / ㉓ 档案
# ---------------------------------------------------------------------------
def complementary_archive_sheet_name(ctx: ReportContext) -> str:
    c = ctx.complementary
    suffix = (c.get("archive_sheet_suffix") or c.get("product_name_zh") or "").strip()
    if suffix:
        return f"㉓{suffix}-互补档案"
    return "㉓互补档案"


def sheet_compare(wb, ctx: ReportContext):
    ws = wb.create_sheet("⑲互补维度对照表")
    set_cols(ws, [22, 42, 28, 42, 28, 36])
    left = (ctx.data.get("compare") or {}).get("left_label") or ctx.product_label
    right = (ctx.data.get("compare") or {}).get("right_label") or (
        ctx.complementary_label if ctx.complementary_enabled else "互补品类（未指定）"
    )
    title_bar(ws, 1, 1, 6, f"⑲ 互补维度对照表：{left} vs {right}（同维度并列，禁止串数）")
    _note_row(ws, 2, 6, "仅在两边都出现、或明确缺一边时列出。单位、口径、来源分列。空缺写「本产品源数据不足」。")
    header_row(ws, 3, [
        "维度", left, "左侧来源与口径", right, "右侧来源与口径", "对照说明（非结论外推）",
    ], fill_rgb=GREEN_DK, height=32)
    data = ctx.data.get("compare") or {}
    rows = section_rows(data)
    miss_l = f"本产品源数据不足（已核对：{ctx.sources_checked()}）"
    miss_r = f"本产品源数据不足（已核对：{ctx.sources_checked()}）"
    if not rows:
        missing_banner(ws, 4, 1, 6, "同维度并列对照", ctx.sources_checked(),
                       "未提供对照行。若无互补品类，本表保留表头。")
        ctx.rec("⑲互补维度对照表", "同维度并列对照", "missing", ctx.sources_checked())
        write_row(ws, 5, ["（待补充维度）", miss_l, "", miss_r, "", ""], fill_rgb=MISSING_FILL, height=28)
    else:
        for i, row in enumerate(rows):
            vals = _row_values(row, ["dimension", "left", "left_source", "right", "right_source", "notes"], 6)
            # if one side blank, use explicit missing label
            if vals[1] == MISSING:
                vals[1] = miss_l
            if vals[3] == MISSING:
                vals[3] = miss_r
            write_row(ws, 4 + i, vals, fill_rgb=zebra(i), height=36)
        ctx.rec("⑲互补维度对照表", "同维度并列对照", "filled", _sources(ctx, data))
    setup_sheet(ws, ctx, tab_color=COMP_HD, freeze="A4")
    return ws


def sheet_sop(wb, ctx: ReportContext):
    ws = wb.create_sheet("⑳SOP选品门禁")
    set_cols(ws, [28, 26, 40, 42, 32, 22, 22])
    gate = ctx.sop_is_decision_gate
    title_bar(ws, 1, 1, 7, "⑳ SOP 选品门禁" + ("（已声明作为决策门禁）" if gate else "（默认仅作客观对照，不作裁决）"))
    note = ("输入已将 sop_is_decision_gate 设为 true，本页可按给定框架做门禁判断，但仍不得编造缺失指标。"
            if gate else
            "阈值属于 SOP 框架原句，不是本项目源数据自己的立项标准。本页只做「客观对照」，不作通过/立项裁决。"
            "不要把「可对照」理解成「已通过 SOP」。")
    _note_row(ws, 2, 7, note, height=32)
    header_row(ws, 3, ["阶段", "门禁主题（SOP 框架）", "框架原阈值（对照，非自动立项标准）",
                       "本产品可对照的事实", "对照备注", "状态", "框架来源"], fill_rgb=ORANGE, height=36)
    data = ctx.data.get("sop_gates") or {}
    framework_source = data.get("framework_source") or "SOP 框架（对照）"
    include_default = data.get("include_default_framework", True)
    provided = section_rows(data)
    provided_map = {}
    extra_rows = []
    for row in provided:
        if isinstance(row, dict):
            key = (row.get("stage"), row.get("topic"))
            provided_map[key] = row
            # also index by topic
            provided_map[row.get("topic")] = row
        else:
            extra_rows.append(row)

    rows_out = []
    if include_default:
        for stage, topic, threshold in D.SOP_FRAMEWORK_ROWS:
            row = provided_map.get((stage, topic)) or provided_map.get(topic)
            if row and isinstance(row, dict):
                rows_out.append([
                    row.get("stage") or stage,
                    row.get("topic") or topic,
                    row.get("threshold") or threshold,
                    cell_value(row_get(row, "fact", "本产品可对照的事实")),
                    cell_value(row_get(row, "notes", "对照备注"), default=""),
                    cell_value(row_get(row, "status"), default="源数据不足"),
                    row.get("source") or framework_source,
                ])
            else:
                rows_out.append([stage, topic, threshold, MISSING, "未提供对照事实", "源数据不足", framework_source])
    else:
        for row in provided:
            rows_out.append(_row_values(row, ["stage", "topic", "threshold", "fact", "notes", "status", "source"], 7))

    any_fact = False
    for i, row in enumerate(rows_out):
        st = str(row[5] or "")
        if row[3] != MISSING and "源数据不足" not in st:
            any_fact = True
        fill = GREEN_LT if st.startswith("可对照") or st in {"filled", "已填写", "通过", "未通过"} else (
            YELLOW_LT if "部分" in st else MISSING_FILL
        )
        write_row(ws, 4 + i, row, fill_rgb=fill, height=40)
    ctx.rec("⑳SOP选品门禁", "框架对照", "partial" if any_fact else "missing",
            _sources(ctx, data) if any_fact else ctx.sources_checked())
    remark(ws, 4 + len(rows_out), 1, 7,
           "除非业务明确采用该 SOP 阈值作为决策门禁，否则本页只作检查清单。缺失指标不得判失败或成功。",
           height=32)
    setup_sheet(ws, ctx, tab_color=BLUE_HD, freeze="A4")
    return ws


def sheet_gates(wb, ctx: ReportContext):
    ws = wb.create_sheet("㉑立项检查清单")
    set_cols(ws, [22, 36, 40, 28, 16, 22])
    title_bar(ws, 1, 1, 6, "㉑ 立项前 / 立项后检查清单（框架保留，不含其他品类后台数据）")
    _note_row(ws, 2, 6, "立项前后检查项为框架。无商探/后台导出时不得填写其他项目工作簿中的后台数字。")
    data = ctx.data.get("checklist") or {}

    section_bar(ws, 3, 1, 6, "立项前检查项（框架）")
    header_row(ws, 4, ["分析维度（框架）", "框架常用观察点", "本产品现有信息", "结论栏", "状态", "来源"], fill_rgb=ORANGE)
    pre_map = {}
    for row in section_rows(data.get("pre")):
        if isinstance(row, dict):
            pre_map[row.get("dimension") or row.get("分析维度（框架）")] = row
        elif isinstance(row, (list, tuple)) and row:
            pre_map[row[0]] = row
    any_pre = False
    for i, (dim, point) in enumerate(D.CHECKLIST_PRE):
        row = pre_map.get(dim)
        if row is None:
            vals = [dim, point, MISSING, MISSING, "源数据不足", "框架"]
            fill = MISSING_FILL
        else:
            any_pre = True
            if isinstance(row, dict):
                vals = [dim, row.get("checkpoint") or point,
                        cell_value(row_get(row, "evidence", "本产品现有信息")),
                        cell_value(row_get(row, "conclusion", "结论栏")),
                        cell_value(row_get(row, "status"), default="已填写"),
                        cell_value(row_get(row, "source"), default="")]
            else:
                vals = [cell_value(v) for v in (list(row) + [None] * 6)[:6]]
            fill = YELLOW_LT
        write_row(ws, 5 + i, vals, fill_rgb=fill, height=40)

    section_bar(ws, 9, 1, 6, "立项后检查项（框架）")
    header_row(ws, 10, ["检查项（框架）", "说明", "本产品现有信息", "结论栏", "状态", "来源"], fill_rgb=ORANGE)
    post_map = {}
    for row in section_rows(data.get("post")):
        if isinstance(row, dict):
            post_map[row.get("item") or row.get("检查项（框架）")] = row
        elif isinstance(row, (list, tuple)) and row:
            post_map[row[0]] = row
    any_post = False
    for i, (item, desc) in enumerate(D.CHECKLIST_POST):
        row = post_map.get(item)
        if row is None:
            vals = [item, desc, MISSING, MISSING, "源数据不足", "框架"]
            fill = MISSING_FILL
        else:
            any_post = True
            if isinstance(row, dict):
                vals = [item, row.get("notes") or desc,
                        cell_value(row_get(row, "evidence")),
                        cell_value(row_get(row, "conclusion")),
                        cell_value(row_get(row, "status"), default="已填写"),
                        cell_value(row_get(row, "source"), default="")]
            else:
                vals = [cell_value(v) for v in (list(row) + [None] * 6)[:6]]
            fill = YELLOW_LT
        write_row(ws, 11 + i, vals, fill_rgb=fill, height=28)

    section_bar(ws, 15, 1, 6, "后台数据（商探）框架字段")
    backend = data.get("backend") or {}
    if not has_rows(backend):
        missing_banner(ws, 16, 1, 6, "商探/后台关键词与商品导出（搜索量趋势、点击、转化、PPC 等）",
                       ctx.sources_checked(), section_note(backend))
        ctx.rec("㉑立项检查清单", "立项前/后及商探后台",
                "partial" if any_pre or any_post else "missing", ctx.sources_checked())
    else:
        header_row(ws, 16, ["字段", "数值", "口径", "来源", "说明", ""], fill_rgb=ORANGE)
        _write_data_rows(ws, 17, section_rows(backend),
                         ["field", "value", "scope", "source", "notes"], 6, row_height=22)
        ctx.rec("㉑立项检查清单", "立项前/后及商探后台", "partial", _sources(ctx, data))
    setup_sheet(ws, ctx, tab_color=GRAY_HD)
    return ws


def sheet_voc_def(wb, ctx: ReportContext):
    ws = wb.create_sheet("㉒产品定义与VOC")
    set_cols(ws, [8, 20, 40, 20, 40, 22])
    title_bar(ws, 1, 1, 6, "㉒ 产品定义与 Voice of Customer")
    _note_row(ws, 2, 6, "VOC 表头：问题描述 / 问题类别 / 对应机会点。不使用其他品类的 VOC 条目。机会点不是已批准设计方案。")
    data = ctx.data.get("voc_def") or {}

    section_bar(ws, 3, 1, 6, "VOC：差评 / 痛点 → 机会点（非已批准设计方案）")
    header_row(ws, 4, ["序号", "产品类型", "问题描述", "问题类别（编目）", "对应机会点 / 改进方向", "来源"], fill_rgb=ORANGE)
    voc = section_rows(data.get("voc_rows") or data.get("voc"))
    r = 5
    if not voc:
        missing_banner(ws, r, 1, 6, "VOC 对照表", ctx.sources_checked(), section_note(data.get("voc_rows")))
        ctx.rec("㉒产品定义与VOC", "VOC 对照表", "missing", ctx.sources_checked())
        r += 1
    else:
        for i, row in enumerate(voc):
            vals = _row_values(row, ["seq", "product_type", "problem", "category", "opportunity", "source"], 6)
            if vals[0] == MISSING:
                vals[0] = i + 1
            write_row(ws, r + i, vals, fill_rgb=zebra(i), height=32)
        r += len(voc)
        ctx.rec("㉒产品定义与VOC", "VOC 对照表", "filled", _sources(ctx, data.get("voc_rows") or data))

    r += 1
    section_bar(ws, r, 1, 6, "产品定义待定项")
    r += 1
    header_row(ws, r, ["拟定义项（框架）", "可写入的依据", "仍待定义", "状态", "", ""], fill_rgb=ORANGE)
    r += 1
    defs = section_rows(data.get("definition_rows") or data.get("definitions"))
    def_map = {}
    for row in defs:
        if isinstance(row, dict):
            def_map[row.get("item") or row.get("拟定义项（框架）")] = row
        elif isinstance(row, (list, tuple)) and row:
            def_map[row[0]] = row
    items = list(D.VOC_DEF_ITEMS)
    for key in def_map:
        if key and key not in items:
            items.append(key)
    any_def = False
    for i, item in enumerate(items):
        row = def_map.get(item)
        if row is None:
            vals = [item, MISSING, MISSING, "源数据不足", "", ""]
            fill = MISSING_FILL
        else:
            any_def = True
            if isinstance(row, dict):
                vals = [item, cell_value(row_get(row, "evidence", "可写入的依据")),
                        cell_value(row_get(row, "pending", "仍待定义")),
                        cell_value(row_get(row, "status"), default="部分填写"), "", ""]
            else:
                vals = [cell_value(v) for v in (list(row) + [None] * 6)[:6]]
            fill = YELLOW_LT if "源数据不足" in str(vals[3]) or vals[2] == MISSING else GREEN_LT
        write_row(ws, r + i, vals, fill_rgb=fill, height=32)
    ctx.rec("㉒产品定义与VOC", "产品定义待定项", "partial" if any_def else "missing",
            _sources(ctx, data) if any_def else ctx.sources_checked())
    setup_sheet(ws, ctx, tab_color=BLUE_HD, freeze="A5")
    return ws


def sheet_archive(wb, ctx: ReportContext):
    name = complementary_archive_sheet_name(ctx)
    ws = wb.create_sheet(name)
    set_cols(ws, [16, 18, 70, 22])
    title = f"㉓ {ctx.complementary_label} — 互补档案" if ctx.complementary_enabled else "㉓ 互补档案"
    title_bar(ws, 1, 1, 4, title, fill_rgb=COMP_HD, color=WHITE)
    _note_row(ws, 2, 4, "本页是互补品类的独立档案，防止数字串到主体产品章节。无互补品类时保留表头并标「源数据不足」。")
    data = ctx.data.get("complementary_archive") or {}
    if ctx.complementary_enabled:
        complementary_banner(ws, 3, 1, 4, ctx.complementary_banner_text("独立档案"))
        r = 4
    else:
        r = 3
    header_row(ws, r, ["模块", "调研项", "内容（原文整理）", "来源"], fill_rgb=ORANGE)
    r += 1
    rows = section_rows(data)
    if not rows:
        missing_banner(ws, r, 1, 4, "互补档案摘要", ctx.sources_checked(),
                       section_note(data) or ("未指定互补品类。" if not ctx.complementary_enabled else "未提供档案行。"))
        ctx.rec(name, "市场/竞争/产品/总结摘要", "missing", ctx.sources_checked())
        r += 1
    else:
        r = _write_data_rows(ws, r, rows, ["module", "item", "text", "source"], 4, row_height=36, complementary=True)
        ctx.rec(name, "市场/竞争/产品/总结摘要", "filled", _sources(ctx, data))
    images = data.get("images") if isinstance(data, dict) else None
    if images:
        r += 1
        section_bar(ws, r, 1, 4, "源表截图（均标注为互补品类）", fill_rgb=COMP_HD)
        r += 1
        for img in images:
            path = img.get("path") if isinstance(img, dict) else img
            cap = img.get("caption") if isinstance(img, dict) else ""
            if cap:
                apply(ws.cell(r, 1), value=cap, size=8, italic=True, color=NOTE, fill_rgb=GRAY_LT)
                merge(ws, f"A{r}", f"D{r}")
                r += 1
            add_image(ws, ctx.resolve_image(path), r, 1)
            r += 12
        ctx.rec(name, "互补截图", "filled", _sources(ctx, data))
    setup_sheet(ws, ctx, tab_color=COMP_HD, freeze="A5")
    return ws


# ---------------------------------------------------------------------------
# Registry
# ---------------------------------------------------------------------------
# Order matters. TOC is built last so it can read ctx.statuses from other sheets,
# but the sheet must still appear second. We create a placeholder then rebuild,
# or we compute statuses as we go and insert TOC first with a second pass.

CORE_BUILDERS = [
    ("cover", sheet_cover),
    ("market_background", sheet_market_bg),
    ("google_trends", sheet_trends),
    ("keywords", sheet_keywords),
    ("top200", sheet_top200),
    ("top100_tags", sheet_top100_tag),
    ("market_dashboard", sheet_market_dashboard),
    ("competitors", sheet_competitors),
    ("qa_rv", sheet_qa),
    ("profit", sheet_profit),
    ("roi", sheet_roi),
    ("suppliers", sheet_supplier),
    ("spec", sheet_spec),
    ("approval", sheet_approval),
    ("launch", sheet_launch),
    ("compliance", sheet_compliance),
    ("product_types", sheet_product_types),
    ("params", sheet_params),
    ("price_1688", sheet_price),
    ("opportunities", sheet_opportunity),
    ("compare", sheet_compare),
    ("sop_gates", sheet_sop),
    ("checklist", sheet_gates),
    ("voc_def", sheet_voc_def),
    ("complementary_archive", sheet_archive),
]


def expected_sheet_names(ctx: ReportContext) -> dict:
    names = {s["key"]: s["name"] for s in D.SHEET_SPECS}
    names["complementary_archive"] = complementary_archive_sheet_name(ctx)
    return names
