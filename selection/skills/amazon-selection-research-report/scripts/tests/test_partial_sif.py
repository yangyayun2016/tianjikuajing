# -*- coding: utf-8 -*-
"""Partial SIF-like fixture fills the corresponding sheets; others stay missing."""
import tempfile
import unittest
from pathlib import Path

from openpyxl import load_workbook

from helpers import SCRIPTS, assert_26_sheets, load_json
from build_report import build_workbook, write_workbook
from lib.styles import MISSING
from adapters.sif import SifAdapter
from adapters.base import merge_fragments


class PartialSifTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = load_json(SCRIPTS / "tests/fixtures/partial_sif.json")
        cls.wb, cls.ctx = build_workbook(cls.data)
        cls.tmp = Path(tempfile.mkdtemp()) / "partial_sif.xlsx"
        write_workbook(cls.wb, cls.tmp)
        cls.saved = load_workbook(cls.tmp)

    @classmethod
    def tearDownClass(cls):
        cls.saved.close()

    def test_26_sheets(self):
        assert_26_sheets(self.saved)

    def _texts(self, name):
        ws = self.saved[name]
        return [str(c.value) for row in ws.iter_rows() for c in row if c.value]

    def test_keywords_filled_from_sif_like_data(self):
        texts = self._texts("③站内竞争情况")
        self.assertTrue(any("example product alpha" in t for t in texts))
        self.assertTrue(any("1280" in t for t in texts))
        self.assertTrue(any("32" in t for t in texts))
        self.assertTrue(any("2.5000%" in t for t in texts))
        self.assertTrue(any("42" in t for t in texts))  # ABA rank
        self.assertTrue(any("user-sif" in t for t in texts))

    def test_top200_and_top100_filled(self):
        t200 = "\n".join(self._texts("top200数据"))
        t100 = "\n".join(self._texts("④top100打标数据"))
        self.assertIn("B0EXAMPLE01", t200)
        self.assertIn("ExampleBrand", t200)
        self.assertIn("19.99", t200)
        self.assertIn("B0EXAMPLE01", t100)
        # tag columns not in fixture stay 源数据不足
        self.assertIn(MISSING, t100)

    def test_dashboard_and_competitors_filled(self):
        dash = "\n".join(self._texts("⑤市场大盘分析"))
        comp = "\n".join(self._texts("⑥竞品分析"))
        self.assertIn("市场集中度", dash)
        self.assertIn("B0EXAMPLE01", comp)
        self.assertIn("spCampaignCount=3", comp)

    def test_profit_partial_other_lines_missing(self):
        texts = self._texts("⑧单品利润测算")
        joined = "\n".join(texts)
        self.assertIn("6.4", joined)
        self.assertIn("采购成本", joined)
        self.assertIn(MISSING, joined)

    def test_unrelated_sheets_remain_missing(self):
        for name in ["②谷歌趋势", "⑩供应商初步审查表", "⑬产品上市时间", "⑭合规排查（专利检索）"]:
            joined = "\n".join(self._texts(name))
            self.assertIn(MISSING, joined)
            self.assertNotIn("B0EXAMPLE01", joined)

    def test_adapter_maps_saved_sif_payloads(self):
        adapter = SifAdapter()
        result = adapter.ingest({
            "meta": self.data["meta"],
            "responses": [
                {
                    "tool": "market_get_asin_profile",
                    "payload": {
                        "asin": "B0EXAMPLE01",
                        "brand": "ExampleBrand",
                        "title": "Example Product Alpha 12V (FIXTURE)",
                        "price": 19.99,
                        "stars": 4.2,
                        "reviewCount": 88,
                    },
                },
                {
                    "tool": "market_get_keyword_history",
                    "payload": {
                        "keyword": "example product alpha",
                        "history": [
                            {"week": "2026-10-01", "abaSearchVolume": 1100, "abaRank": 50},
                            {"week": "2026-11-01", "abaSearchVolume": 1280, "abaRank": 42},
                        ],
                    },
                },
            ],
        })
        self.assertFalse(result.gaps, result.gaps)
        merged = merge_fragments(result)
        asins = [r.get("asin") for r in (merged.get("top200") or {}).get("rows") or []]
        self.assertIn("B0EXAMPLE01", asins)
        kws = (merged.get("keywords") or {}).get("primary") or {}
        rows = kws.get("rows") or []
        self.assertEqual(rows[0]["monthly_search_volume"], 1280)
        self.assertEqual(rows[0]["aba_rank"], 42)

    def test_adapter_gap_when_no_responses(self):
        result = SifAdapter().ingest({"meta": {}})
        self.assertTrue(result.gaps)
        self.assertEqual(result.data, {})


if __name__ == "__main__":
    unittest.main()
