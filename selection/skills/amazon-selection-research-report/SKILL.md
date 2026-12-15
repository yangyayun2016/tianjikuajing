---
name: Amazon selection research report
description: >-
  Use when producing a complete 26-sheet Amazon 综合维度市场调研 Excel (air-fryer-style
  selection-research workbook) from product inputs, official exports, and
  connectors wired for SellerSprite, Sorftime, user-sif advertising/market data,
  Google Trends, and PatSnap.
---

# Amazon 综合维度市场调研报告（26 表）

目标：根据品名、站点、ASIN、时间窗、可选互补品类，以及已连接的 MCP / 用户附带的**官方导出**，生成一份完整格式的综合维度市场调研 Excel。版式对标既有 26 表工作簿（封面、章节编号、绿色视觉语言）。禁止编造数字。缺失不是 0。

本技能是通用模板：不要把任何具体店铺名、助理内部 ID 或个人账号写进报告配方。

## 输入

必填：

- 中文品名（`product_name_zh`）
- 站点，默认 `US`
- 报告日期（按用户时区；默认按 Asia/Shanghai 标注）

常见可选项：

- 英文品名、英文关键词、ASIN 列表、时间窗
- 互补品类（名称必须单独标注；其数字不得写入主体章节）
- 官方导出：卖家精灵 Excel、Sorftime 导出、Google Trends 官方 CSV、PatSnap / 智慧芽报告
- `sop_is_decision_gate`（默认 `false`：⑳ 只作对照，不作立项裁决）

## 前置条件

1. 确认 `user-sif` 已连接。鉴权或额度失败时调用 `query_quota`，说明缺口，停止编造。日常优先私有 `user-sif`，很少使用 MyLevis Hub 公共 SIF。
2. 2026-12-04 核实：Cursor 插件目录中 **没有** SellerSprite / 卖家精灵、Sorftime、PatSnap / 智慧芽插件。这些源通过官方导出摄入；出现 MCP 后再按同一适配器接口接入。**禁止**抓取非官方/内部 API，也 **不要** 把 pytrends 等非官方抓取当作 Google 趋势默认来源。
3. 先清点附件与可自动拉取的 MCP 数据，明确哪些表能填、哪些将标「源数据不足」。
4. 需要 Python 3 与 `openpyxl`。在本技能目录运行构建脚本。

## 禁止事项

- 禁止编造数字、引语或市场事实。没有数据就保留表头并写「源数据不足」。
- 禁止把两个产品的数字混用。互补品类必须标注该品类名称。
- 禁止把 SOP 框架阈值当成该项目自己的立项标准，除非用户声明 `sop_is_decision_gate=true`。
- 禁止把其他品类工作簿里的经验比例、ASIN、销量或财务数字填进本项目。
- 禁止在技能文件、输入 JSON 或报告中写入密钥、令牌、cookie 或登录凭据。
- 购买率只有在同时具备月搜索量与月购买量时才可按「月购买量÷月搜索量」测算，并标注为测算。
- 同一指标多口径必须连同口径引用；来源表述冲突时并列保留，不自行取中值。

## 生成步骤

### 1. 收集输入，建立 JSON 骨架

复制 `examples/sample-input.json` 的结构（该文件是 **EXAMPLE / fixture**，其中的 ASIN 与数字都是虚构的，不得当作真实市场数据）。填写 `meta`，不要复制示例数字。

JSON schema：`scripts/schema.json`。可用：

```bash
python3 scripts/build_report.py --input path/to/input.json --output /tmp/check.xlsx
```

若 schema 失败，先修正 JSON，再继续。不要为了“完整”而补造字段。

### 2. 按数据源图拉取或解析数据

对照 `references/data-source-map.md`。

**user-sif（自动，若已连接且有额度）：**

按 `scripts/adapters/sif.py` 的 `SUGGESTED_CALL_PLAN` 调用，保存原始响应。要点：

1. `query_quota`；可选 `sif_catalog`（0 点）。
2. 对种子/竞品 ASIN：`market_get_asin_profile`。
3. 首次竞品发现：`market_get_keyword_root_competitors`（不要用 `market_discover_competitors` 做首次发现）。
4. 关键词：`market_get_keyword_history` / `market_get_keyword_demand` / `market_get_keyword_root_trend` / `market_get_keyword_competition`。
5. 机会词：`market_screen_keyword_opportunities`。
6. 如需广告/流量摘要：`ads_get_asin_ad_structure`、`ops_get_listing_traffic_overview` 等。
7. 仅当用户给出目标售价与毛利率时：`market_estimate_profit_threshold`（只能填⑧的采购上限，不是完整利润表）。
8. 用 `returnFields` 收窄字段。不要为演示消耗付费额度。

然后将响应交给 `SifAdapter`：

```python
from adapters.sif import SifAdapter
result = SifAdapter().ingest({"meta": meta, "responses": responses})
# 或 response_dir="raw/sif"
```

**官方导出：**

- 卖家精灵 → `SellerSpriteAdapter`
- Sorftime → `SorftimeAdapter`
- Google Trends 官方 CSV → `GoogleTrendsAdapter`
- PatSnap / 智慧芽 → `PatSnapAdapter`

文件签名与环境变量名见 `references/mcp-adapters.md`。无法识别的表头要报告缺口，不要猜数。

用 `adapters.merge_fragments` 合并各适配器结果与手工章节（规格、供应商、立项、排期、认证等）。手工章节只能写入用户或附件中已经出现的内容。

### 3. 构建 Excel

```bash
python3 scripts/build_report.py \
  --input path/to/merged.json \
  --output path/to/{品名}-综合维度市场调研报告.xlsx \
  --assets-dir path/to/images \
  --print-status
```

空模板（全表结构 +「源数据不足」）：

```bash
python3 scripts/build_report.py --template-only --output templates/综合维度市场调研报告-模板.xlsx
```

构建器会生成全部 26 张表。互补品类存在时，最后一张表名为「㉓{互补品名}-互补档案」，否则为「㉓互补档案」。

### 4. 交付

- 完整格式的 xlsx
- 简要说明：哪些表已填 / 部分填写 / 源数据不足，以及数据出处
- 未连接或未附文件的源（卖家精灵、Sorftime、Trends、智慧芽）逐项列出缺口，不要用其他品类数据填补

## 26 表与数据源（摘要）

完整对照见 `references/data-source-map.md` 与 `references/excel-schema.md`。

| 工作表 | 无连接/无附件时 | 有 user-sif 时可填的部分 | 仍需导出或手工 |
|---|---|---|---|
| 项目封面、目录与数据说明 | 元数据 + 出处 | — | provenance 必须登记 |
| ①市场背景调查 | 源数据不足 | 词根/搜索量类指标（若工具返回） | 宏观、卖家画像、多数容量口径 |
| ②谷歌趋势 | 源数据不足 | 否 | 官方 Trends CSV |
| ③站内竞争情况 | 源数据不足 | 搜索量、ABA、需求阶段、词根集中度等 | 购买量、SPR、CPC、AC 推荐词常仍缺 |
| top200 / ④top100打标 | 源数据不足 | ASIN、品牌、价格、评分、评论、BSR 等 profile 列 | 打标列、完整 TOP 样本 |
| ⑤市场大盘分析 | 源数据不足 | 若返回集中度/领导者/长尾等宏观判断 | 自营、新品、客单、月度序列 |
| ⑥竞品分析 | 源数据不足 | ASIN 矩阵 + 可选广告/流量摘要 | 定性品牌卡、Keepa 等 |
| ⑦QA&RV分析 | 源数据不足 | 仅评分/评论数 | 退货率、QA 原文 |
| ⑧⑨⑩⑫⑬ | 源数据不足 | ⑧最多采购成本上限 | 完整财务、供应商、立项、排期 |
| ⑪⑮⑯⑰ | 源数据不足 | 否 | 规格、类型、参数、1688 |
| ⑭专利检索 | 源数据不足 | 否 | PatSnap / 智慧芽 |
| ⑱机会点 | 源数据不足 | 关键词机会筛选（部分） | 产品机会归纳 |
| ⑲⑳㉑㉒㉓ | 结构保留 | ⑳可引用已填事实作对照 | 对照行、VOC、互补档案、后台检查 |

## 如何运行测试

```bash
cd amazon-selection-research-report
python3 -m unittest discover -s scripts/tests -v
```

## 如何新增适配器

见 `references/mcp-adapters.md`「如何新增一个适配器」。保持失败闭合：新源没有数据时只增加 gap，不改已有数字，不发明默认值。
