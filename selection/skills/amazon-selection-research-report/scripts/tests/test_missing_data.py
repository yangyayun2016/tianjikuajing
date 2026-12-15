# -*- coding: utf-8 -*-
"""Missing-data policy: headers remain, 「源数据不足」 is used, no invented numbers."""
import re
import tempfile
import unittest
from pathlib import Path

from openpyxl import load_workbook

from helpers import CANONICAL, ROOT, SCRIPTS, assert_26_sheets, load_json, workbook_text
from build_report import blank_input, build_workbook, write_workbook
from lib.styles import MISSING

# Tokens that must never be baked into the reusable template from the
# format-reference workbooks.
FORBIDDEN_PRODUCT_TOKENS = [
    "电动推车",
    "Electric Wagon Cart",
    "空气炸锅",
    "Litheli",
    "电动托盘搬运车",
    "Electric Pallet Jack",
    "高脚狗碗",
    "MechMaxx",
    "FollowFit",
    "$69.47",
    "182,847",
    "B0EXAMPLE01",  # meta-only / template must not contain sample ASINs either
]

# Market-like numbers that appeared in the wagon report and must not be invented.
FORBIDDEN_NUMBERS = [
    "16705", "16,705", "302538", "127944", "13950",
    "6.89%", "78.5%", "67.5%", "61.8%", "44.3%",
]


class MissingDataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        data = load_json(SCRIPTS / "tests/fixtures/meta_only.json")
        cls.wb, cls.ctx = build_workbook(data)
        cls.tmp = Path(tempfile.mkdtemp()) / "meta_only.xlsx"
        write_workbook(cls.wb, cls.tmp)
        cls.saved = load_workbook(cls.tmp)
        cls.text = workbook_text(cls.tmp)

    @classmethod
    def tearDownClass(cls):
        cls.saved.close()

    def test_26_sheets_generic_archive_name(self):
        assert_26_sheets(self.saved)
        self.assertEqual(self.saved.sheetnames[-1], "㉓互补档案")

    def test_every_data_sheet_marks_missing(self):
        skip = {"项目封面", "目录与数据说明"}
        for name in self.saved.sheetnames:
            if name in skip:
                continue
            texts = [str(c.value) for row in self.saved[name].iter_rows() for c in row if c.value]
            joined = "\n".join(texts)
            self.assertIn(MISSING, joined, f"{name} should mark {MISSING}")

    def test_no_baked_in_reference_product_data(self):
        for token in FORBIDDEN_PRODUCT_TOKENS + FORBIDDEN_NUMBERS:
            self.assertNotIn(token, self.text, f"template/meta-only workbook leaked {token!r}")

    def test_zero_is_not_used_as_missing_search_volume(self):
        # The keyword sheet should not invent a 0 monthly search volume.
        ws = self.saved["③站内竞争情况"]
        # Header row is 3; first data area should be a missing banner or 源数据不足, not 0.
        data_vals = []
        for row in ws.iter_rows(min_row=4, max_col=12, values_only=True):
            data_vals.extend(row)
        # If any numeric 0 appears in search/purchase columns it would be invented.
        # Allow week/index numbers elsewhere; this sheet should not have a 0 volume.
        self.assertFalse(any(v == 0 for v in data_vals), f"unexpected 0 in keyword sheet: {data_vals[:20]}")

    def test_template_only_build(self):
        data = blank_input()
        data["meta"]["report_date"] = "（待填写）"
        wb, _ = build_workbook(data)
        assert_26_sheets(wb)
        self.assertEqual(wb.sheetnames[0], "项目封面")
        self.assertIn("待填写品名", str(wb["项目封面"]["J1"].value))

    def test_cover_and_toc_exist_with_headers(self):
        toc = self.saved["目录与数据说明"]
        headers = [c.value for c in next(toc.iter_rows(min_row=3, max_row=3))]
        self.assertIn("工作表", headers)
        self.assertIn("填写状态", headers)


if __name__ == "__main__":
    unittest.main()
