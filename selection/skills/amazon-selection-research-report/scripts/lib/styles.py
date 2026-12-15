# -*- coding: utf-8 -*-
"""Shared styles and cell helpers. Visual language follows the air-fryer
selection-research workbook (green titles, orange headers, missing-data peach).
"""
from pathlib import Path

from openpyxl.styles import Font, PatternFill, Border, Side, Alignment
from openpyxl.utils import get_column_letter
from openpyxl.drawing.image import Image as XLImage
from openpyxl.worksheet.page import PageMargins

# ----- palette -----
GREEN = "FF92D050"
GREEN_DK = "FF548235"
GREEN_LT = "FFE2EFDA"
ORANGE = "FFE98A00"
ORANGE_LT = "FFFCE4D6"
GRAY_HD = "FFBFBFBF"
GRAY_LT = "FFF2F2F2"
GRAY_MD = "FFD9D9D9"
BLUE_LT = "FFDDEBF7"
BLUE_HD = "FF5B9BD5"
YELLOW_LT = "FFFFF2CC"
YELLOW_HD = "FFFFC000"
RED_HD = "FFC00000"
MISSING_FILL = "FFF8CBAD"
COMP_FILL = "FFF4B183"
COMP_HD = "FFC65911"
TEXT = "FF222222"
WHITE = "FFFFFFFF"
NOTE = "FF747474"
BLACK = "FF000000"
TEAL = "FF0D7377"
TEAL_LT = "FFE6F3F3"

FONT_NAME = "微软雅黑"
MISSING = "「源数据不足」"

thin = Border(
    left=Side(style="thin", color="FFB0B0B0"),
    right=Side(style="thin", color="FFB0B0B0"),
    top=Side(style="thin", color="FFB0B0B0"),
    bottom=Side(style="thin", color="FFB0B0B0"),
)
med_green = Border(
    left=Side(style="medium", color="FF548235"),
    right=Side(style="medium", color="FF548235"),
    top=Side(style="medium", color="FF548235"),
    bottom=Side(style="medium", color="FF548235"),
)


def fill(rgb):
    return PatternFill("solid", fgColor=rgb)


def font(size=11, bold=False, color=TEXT, name=FONT_NAME, italic=False):
    return Font(name=name, size=size, bold=bold, color=color, italic=italic)


def align(h="left", v="center", wrap=True):
    return Alignment(horizontal=h, vertical=v, wrap_text=wrap)


def apply(cell, *, value=None, size=11, bold=False, color=TEXT, fill_rgb=None,
          h="left", v="center", wrap=True, border=True, italic=False, num_fmt=None):
    if value is not None:
        cell.value = value
    cell.font = font(size, bold, color, italic=italic)
    cell.alignment = align(h, v, wrap)
    if fill_rgb:
        cell.fill = fill(fill_rgb)
    if border:
        cell.border = thin
    if num_fmt:
        cell.number_format = num_fmt
    return cell


def merge(ws, start, end):
    rng = f"{start}:{end}"
    if rng not in [str(m) for m in ws.merged_cells.ranges]:
        ws.merge_cells(rng)


def set_row(ws, row, height):
    ws.row_dimensions[row].height = height


def set_cols(ws, widths):
    if isinstance(widths, dict):
        for k, v in widths.items():
            letter = get_column_letter(k) if isinstance(k, int) else k
            ws.column_dimensions[letter].width = v
    else:
        for i, v in enumerate(widths, 1):
            ws.column_dimensions[get_column_letter(i)].width = v


def title_bar(ws, row, start_col, end_col, text, fill_rgb=GREEN, size=16, height=28, color=TEXT):
    c1 = get_column_letter(start_col)
    c2 = get_column_letter(end_col)
    merge(ws, f"{c1}{row}", f"{c2}{row}")
    apply(ws.cell(row, start_col), value=text, size=size, bold=True, color=color,
          fill_rgb=fill_rgb, h="left", v="center")
    for col in range(start_col + 1, end_col + 1):
        apply(ws.cell(row, col), fill_rgb=fill_rgb)
    set_row(ws, row, height)


def section_bar(ws, row, start_col, end_col, text, fill_rgb=GREEN_DK, size=12, height=22, color=WHITE):
    title_bar(ws, row, start_col, end_col, text, fill_rgb=fill_rgb, size=size, height=height, color=color)


def remark(ws, row, start_col, end_col, text, fill_rgb=YELLOW_LT, height=36):
    c1 = get_column_letter(start_col)
    c2 = get_column_letter(end_col)
    merge(ws, f"{c1}{row}", f"{c2}{row}")
    prefix = "" if (text.startswith("备注") or text.startswith("注意")) else "备注："
    apply(ws.cell(row, start_col), value=prefix + text,
          size=9, color=NOTE, fill_rgb=fill_rgb, italic=True)
    for col in range(start_col + 1, end_col + 1):
        apply(ws.cell(row, col), fill_rgb=fill_rgb)
    set_row(ws, row, height)


def missing_banner(ws, row, start_col, end_col, section, sources_checked="", extra="", height=40):
    text = f"{MISSING}本节：{section}。"
    if sources_checked:
        text += f"已核对：{sources_checked}。"
    if extra:
        text += " " + extra
    c1 = get_column_letter(start_col)
    c2 = get_column_letter(end_col)
    merge(ws, f"{c1}{row}", f"{c2}{row}")
    apply(ws.cell(row, start_col), value=text, size=10, bold=True, color=RED_HD,
          fill_rgb=MISSING_FILL, h="left", v="center")
    for col in range(start_col + 1, end_col + 1):
        apply(ws.cell(row, col), fill_rgb=MISSING_FILL)
    set_row(ws, row, height)
    return text


def complementary_banner(ws, row, start_col, end_col, text, height=28):
    c1 = get_column_letter(start_col)
    c2 = get_column_letter(end_col)
    merge(ws, f"{c1}{row}", f"{c2}{row}")
    apply(ws.cell(row, start_col), value=text, size=10, bold=True, color=WHITE,
          fill_rgb=COMP_HD, h="left", v="center")
    for col in range(start_col + 1, end_col + 1):
        apply(ws.cell(row, col), fill_rgb=COMP_HD)
    set_row(ws, row, height)


def header_row(ws, row, headers, fill_rgb=ORANGE, color=WHITE, height=22, start_col=1):
    for i, h in enumerate(headers):
        apply(ws.cell(row, start_col + i), value=h, size=10, bold=True, color=color,
              fill_rgb=fill_rgb, h="center")
    set_row(ws, row, height)


def write_row(ws, row, values, fill_rgb=None, size=10, bold=False, height=18, start_col=1, h="left"):
    for i, v in enumerate(values):
        rgb = fill_rgb[i] if isinstance(fill_rgb, (list, tuple)) else fill_rgb
        hh = h[i] if isinstance(h, (list, tuple)) else h
        apply(ws.cell(row, start_col + i), value=v, size=size, bold=bold,
              fill_rgb=rgb, h=hh, v="center")
    if height:
        set_row(ws, row, height)


def zebra(i, base=WHITE, alt=GRAY_LT):
    return alt if i % 2 else base


def add_image(ws, path, row, col, max_w=520, max_h=280):
    path = Path(path) if path else None
    if path is None or not path.exists():
        label = path.name if path else "（未提供图片路径）"
        apply(ws.cell(row, col), value=f"（图片缺失：{label}）", size=9, color=RED_HD, fill_rgb=MISSING_FILL)
        return None
    img = XLImage(str(path))
    w, h = img.width, img.height
    scale = min(max_w / float(w), max_h / float(h), 1.0)
    img.width = int(w * scale)
    img.height = int(h * scale)
    img.anchor = f"{get_column_letter(col)}{row}"
    ws.add_image(img)
    return img.width, img.height


def setup_sheet(ws, ctx, tab_color=GREEN, freeze="A3", print_title_rows="1:2",
                paper="A3", landscape=True, fit_width=1, fit_height=0):
    if tab_color:
        ws.sheet_properties.tabColor = tab_color
    if freeze:
        ws.freeze_panes = freeze
    ws.page_setup.orientation = "landscape" if landscape else "portrait"
    ws.page_setup.paperSize = ws.PAPERSIZE_A3 if paper == "A3" else ws.PAPERSIZE_A4
    ws.page_setup.fitToPage = True
    ws.page_setup.fitToWidth = fit_width
    ws.page_setup.fitToHeight = fit_height if fit_height else 0
    ws.page_setup.horizontalCentered = True
    ws.page_margins = PageMargins(left=0.4, right=0.4, top=0.5, bottom=0.5, header=0.25, footer=0.25)
    ws.sheet_view.showGridLines = False
    ws.sheet_view.zoomScale = 100
    if print_title_rows:
        ws.print_title_rows = print_title_rows
    ws.page_setup.horizontalDpi = 200
    product = ctx.product_label
    date_s = ctx.date_label
    rid = ctx.report_id or ""
    ws.oddFooter.center.text = f'&"微软雅黑"&8{product} 综合维度市场调研报告  |  页码 &P / &N  |  数据日期 {date_s}'
    ws.oddHeader.left.text = f'&"微软雅黑"&8{product}'
    ws.oddHeader.right.text = f'&"微软雅黑"&8{rid}' if rid else '&"微软雅黑"&8'
