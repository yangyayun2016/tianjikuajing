# 适配器契约

本技能通过适配器把 MCP 响应或**官方导出文件**变成报告 JSON 片段。适配器不编造数字，不抓取非官方/内部 API，文件中不存放密钥、令牌或登录凭据。

Python 入口：`scripts/adapters/`。所有适配器实现 `ingest(context) -> AdapterResult`。

## 环境变量（仅名称，不含值）

| 适配器 | 可选环境变量名 | 说明 |
|---|---|---|
| user-sif | `SIF_MCP_ENDPOINT`、`SIF_COUNTRY_DEFAULT` | 优先使用已连接的私有 MCP 命名空间 `user-sif`。不要把 token/cookie 写入技能或输入 JSON。日常数据优先私有 SIF，很少使用 MyLevis Hub 公共 SIF。 |
| 卖家精灵 / SellerSprite | `SELLERSPRITE_EXPORT_DIR` | 2026-12-04 无官方插件。目录指向官方 Excel/CSV 导出。 |
| Sorftime | `SORFTIME_EXPORT_DIR` | 同上，官方导出目录。 |
| Google Trends | `GOOGLE_TRENDS_EXPORT_DIR` | 官方 CSV 目录。不要把非官方抓取设为默认。 |
| PatSnap / 智慧芽 | `PATSNAP_EXPORT_DIR` | 官方检索报告目录。 |

新增源时：增加适配器类、在 `ADAPTERS` 注册、在本文件补充签名，不必改构建器核心。

## user-sif（已连接）

- 命名空间：`user-sif`
- 建议先调用 `query_quota`；`sif_catalog` 为 0 点，可查工具与单次扣点。
- 不要为演示产品消耗付费额度；若为确认字段名而调用，须收窄 `returnFields` 并记录已消耗额度。
- 首次竞品发现必须用 `market_get_keyword_root_competitors`，不要用 `market_discover_competitors`。
- 典型入参形状（以工具 schema 为准）：`asin`、`country`（默认 US）、`keyword` / `keyword_root`、`start_date` / `end_date`、`granularity`（day/week/month）、`returnFields`、分页 `pageNum`。
- 智能体负责实际调用 MCP，把原始响应当作 `{ "tool": "<tool_name>", "payload": {…}, "retrieved_at": "…" }` 交给 `SifAdapter.ingest`。也可把原始 JSON 放到目录中，文件名 `{tool_name}__{asin_or_keyword}.json`。
- 映射结果写入 `keywords`、`top200`、`top100_tags`、`market_dashboard`、`competitors`、`profit`（仅采购上限）、`opportunities`（关键词向）等。缺键就留空，由构建器标记「源数据不足」。
- 推荐调用顺序见 `scripts/adapters/sif.py` 中的 `SUGGESTED_CALL_PLAN`。

## 卖家精灵 / SellerSprite（官方导出）

识别方式：**表头别名**，不以哈希文件名为准。

关键词表至少识别其中 2 列才映射：关键词 / Keyword / 搜索词、月搜索量 / Search Volume、月购买量、ABA排名、SPR、相关度、购买率。

Listing 表至少识别其中 2 列：ASIN、品牌、标题、价格、评分、评论数、BSR、月销量、月销售额、上架时间、卖家、卖家类型。

无法对齐表头时返回 structured gap，不猜测数字。出现 MCP 后，保持同一 `ingest()` 接口，把工具响应映射到相同 JSON 键。

## Sorftime（官方导出）

大盘表别名：指标、口径、数值、单位、说明。

竞品 / listing 表复用与卖家精灵类似的 ASIN 列别名。

无法对齐则 gap。

## Google Trends（官方 CSV + 未来 MCP 接口）

官方 CSV 常见签名（文件开头数行）：

- `Category:` / `类别:`
- `Interest over time` / `时间范围内的兴趣趋势`
- `Interest by region` / `感兴趣的地区`
- `Related queries` / `相关查询`
- 或时间序列表头 `Week` / `Month` / `Day` / `周` / `月`

解析规则：

- 指数为相对 0–100；不同词、不同文件、与 ABA 搜索量均不可直接比较。
- 缺失期或 `<1` 不写成 0。
- **不要**默认使用 pytrends 或其他非官方抓取。
- 未来 MCP：实现相同 `ingest(context)`，`context["responses"]` 放入工具载荷即可。

## PatSnap / 智慧芽（官方报告）

专利表别名（至少 2 列）：专利号 / 公开号 / Publication Number、标题 / 发明名称、申请人 / 专利权人 / Assignee、法律状态、摘要。

无报告时，⑭ 专利栏保持「源数据不足」，禁止编造检索结果。

## 如何新增一个适配器

1. 在 `scripts/adapters/` 新增模块，继承 `BaseAdapter`，实现 `ingest`。
2. 只映射有把握的字段；否则追加 `Gap`。
3. 在 `scripts/adapters/__init__.py` 的 `ADAPTERS` 注册。
4. 用 `merge_fragments(*results)` 合并到主 JSON，再跑 `validate` 与 `build_report.py`。
5. 在本文件和 `data-source-map.md` 补充来源说明与官方导出签名。
6. 增加夹具测试：有文件时应填写对应表；无文件时应返回 gap 且不出现发明数字。

合并示例：

```python
from adapters import SifAdapter, SellerSpriteAdapter, GoogleTrendsAdapter, merge_fragments
from pathlib import Path
import json

meta = json.loads(Path("input-meta.json").read_text())
fragments = [
    {"meta": meta},
    SifAdapter().ingest({"meta": meta, "response_dir": "raw/sif"}),
    SellerSpriteAdapter().ingest({"files": ["exports/sellersprite.xlsx"]}),
    GoogleTrendsAdapter().ingest({"files": ["exports/trends.csv"]}),
]
data = merge_fragments(*fragments)
# then: python scripts/build_report.py --input merged.json --output report.xlsx
```
