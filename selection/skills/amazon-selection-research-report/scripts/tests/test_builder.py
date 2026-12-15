# -*- coding: utf-8 -*-
import tempfile
import unittest
from pathlib import Path

from openpyxl import load_workbook

from helpers import ROOT, assert_26_sheets, load_json
from build_report import build_workbook, write_workbook
from lib.styles import MISSING


class BuilderTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = load_json(ROOT / "examples/sample-input.json")
        cls.wb, cls.ctx = build_workbook(cls.data)
        cls.tmp = Path(tempfile.mkdtemp()) / "sample.xlsx"
        write_workbook(cls.wb, cls.tmp)
        cls.saved = load_workbook(cls.tmp)

    @classmethod
    def tearDownClass(cls):
        cls.saved.close()

    def test_26_sheets_and_order(self):
        assert_26_sheets(self.saved, complementary_name="示例互补品类乙")
        self.assertEqual(self.saved.sheetnames[0], "项目封面")
        self.assertEqual(self.saved.sheetnames[1], "目录与数据说明")
        self.assertEqual(self.saved.sheetnames[-1], "㉓示例互补品类乙-互补档案")

    def test_cover_uses_meta(self):
        ws = self.saved["项目封面"]
        self.assertIn("示例产品甲", str(ws["J1"].value))
        self.assertIn("Example Product Alpha", str(ws["J1"].value))
        self.assertIn("example product alpha", str(ws["L4"].value))
        self.assertIn("2026-12-04", str(ws["Q4"].value))
        self.assertIn("EX-20261204", str(ws["V4"].value))

    def test_keywords_fill_and_purchase_rate(self):
        ws = self.saved["③站内竞争情况"]
        texts = [str(c.value) for row in ws.iter_rows() for c in row if c.value]
        self.assertTrue(any("example product alpha" in t for t in texts))
        self.assertTrue(any("1280" in t for t in texts))
        # 32/1280 = 2.5000%
        self.assertTrue(any("2.5000%" in t for t in texts))
        # second keyword missing purchase volume → 源数据不足 for rate
        self.assertTrue(any("example gadget" in t for t in texts))
        self.assertTrue(any("未测算" in t or MISSING in t for t in texts))

    def test_top200_has_fixture_asin_only(self):
        ws = self.saved["top200数据"]
        texts = [str(c.value) for row in ws.iter_rows() for c in row if c.value]
        self.assertTrue(any("B0EXAMPLE01" in t for t in texts))
        self.assertFalse(any("B0EXAMPLE99" in t for t in texts))

    def test_output_file_exists(self):
        self.assertTrue(self.tmp.exists())
        self.assertGreater(self.tmp.stat().st_size, 10_000)


if __name__ == "__main__":
    unittest.main()
