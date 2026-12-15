# 字段与数据源对照

说明以 **2026-12-04** 的连接现状为准：`user-sif`（私有 SIF MCP）已连接可用；Cursor 插件目录中 **没有** 卖家精灵 / SellerSprite、Sorftime、PatSnap / 智慧芽插件。日常优先使用已连接的私有 `user-sif`，很少使用 MyLevis Hub 公共 SIF。

图例：

- **可填**：提供对应工具响应或官方导出后，适配器可映射到 JSON。
- **部分**：只能覆盖部分栏目，其余仍为「源数据不足」。
- **导出/手工**：需要官方导出、附件或人工录入。
- **组装**：由已填章节汇总，不单独造数。

| 工作表 | 主要字段 | 首选来源 | 备选 | 状态（无附件时） |
|---|---|---|---|---|
| 项目封面 | 品名、关键词、日期、编号、站点 | 用户输入 `meta` | — | 元数据可填 |
| 目录与数据说明 | 导航、填写状态、provenance | 构建脚本 + `provenance` | — | 必须登记出处 |
| ①市场背景调查 · 宏观 | 政策/人口/渠道大盘 | 手工 | — | 源数据不足 |
| ① · 行业容量 | 体量、均价、搜索、头部腰部 | 卖家精灵市场/关键词导出 | `user-sif`：`market_get_keyword_root_trend`、`market_get_keyword_history`（仅当返回相应字段） | 通常不足；SIF 只能部分覆盖搜索量类指标 |
| ① · 卖家画像 | 店铺类型、属地、FBA/FBM、分层 | 卖家精灵卖家/市场导出 | 手工 | 源数据不足 |
| ②谷歌趋势 | 季节性/生命周期/区域 | 官方 Google Trends CSV | 未来 Trends MCP（同一适配器接口） | 源数据不足。禁止默认使用非官方抓取（含 pytrends） |
| ③站内竞争情况 | 搜索量、购买量、ABA、SPR、集中度 | `user-sif`：`market_get_keyword_history`、`market_get_keyword_demand`、`market_get_keyword_root_trend`、`market_get_keyword_competition`、`market_get_asin_keyword_signals`、`market_get_asin_aba_footprint`、`market_screen_keyword_opportunities` | 卖家精灵关键词导出 | 无响应则整表不足。购买量/SPR/AC 推荐词常仍缺，标不足 |
| top200数据 | listing 明细 | `user-sif`：`market_get_keyword_root_competitors`、`market_discover_competitors`（深挖，非首次发现）、`market_get_asin_profile`、`ops_get_asin_sales_list` | 卖家精灵 / Sorftime 官方 listing 导出 | 无样本则空表 + 不足。不补齐 200 行 |
| ④top100打标数据 | 规格/场景/自营/新品打标 | 同上 profile 列可先填；打标列多为手工或卖家精灵分析表 | — | 部分（有 ASIN 时）或不足 |
| ⑤市场大盘分析 | 集中度/自营/新品/客单/评论 | `user-sif`：`market_get_keyword_root_competitors`（若返回集中度/领导者/长尾）、`market_get_keyword_root_trend`、`market_get_keyword_history` | 卖家精灵/Sorftime 大盘导出 | 仅映射实际返回字段。自营占比、新品占比、客单价常需导出 |
| ⑤ · 月度序列 | 月度大盘/多维占比 | 卖家精灵/Sorftime 时间序列导出 | SIF 历史（关键词级，口径不同必须标注） | 源数据不足时不补 0 |
| ⑥竞品分析 · 品牌卡 | 代表品牌定性 | 手工 / 导出 | — | 源数据不足 |
| ⑥ · ASIN 矩阵 | 价格、评分、评论、BSR、上架、广告结构 | `user-sif`：`market_get_keyword_root_competitors`、`market_get_asin_profile`、`ads_get_asin_ad_structure`、`ads_get_asin_ad_historical_feature_profile`、`ops_get_listing_traffic_overview` | Sorftime / 卖家精灵竞品导出 | 有 ASIN 则可部分填写 |
| ⑦QA&RV · 退货率 / QA 原文 | 退货率、差评原句 | 卖家精灵/手工/评论导出 | — | `market_get_asin_profile` 只有评分和评论数，**不能**当作退货率或 QA 原文 |
| ⑧单品利润测算 | 完整成本结构 | 手工成本与费用 | `user-sif`：`market_estimate_profit_threshold`（仅采购成本上限，且需用户提供目标售价与毛利率） | 通常整表不足；SIF 最多部分填写采购上限 |
| ⑨项目ROI核算 | 首单、预算、回本 | 手工 | — | 源数据不足 |
| ⑩供应商初步审查表 | 工厂尽调 | 手工 / 工厂资料 | ⑰ 的 1688 链接只作线索，不能替代本表 | 源数据不足 |
| ⑪产品规格书 | 规格/卖点/场景/人群 | 手工、1688、卖家精灵产品资料 | — | 源数据不足 |
| ⑫产品立项表 | 评估与会签 | 手工 | 可转录已有定性，但不是批复 | 源数据不足 |
| ⑬产品上市时间 | 周排期 | 手工 | 季节性注释可引用②，但不是计划 | 源数据不足 |
| ⑭认证清单 | 认证要求 | 手工 / 法规清单 | — | 有输入才填 |
| ⑭专利检索 | 专利号/法律状态 | PatSnap / 智慧芽官方报告（或未来 MCP） | 手工检索结论（须注明） | 源数据不足。禁止编造检索结果 |
| ⑮⑯⑰ | 类型拆解、参数、价格带、1688 | 手工 + 1688 页面/截图 + 卖家精灵价格带导出 | — | 源数据不足 |
| ⑱机会点 | 空白市场、机会词 | 手工归纳；`user-sif`：`market_screen_keyword_opportunities`、`market_assess_keyword_promotion`（关键词向） | Sorftime 机会导出 | 无输入则不足 |
| ⑲互补对照 | 同维度并列 | **组装**自主体与互补两侧已有数据 | — | 无对照行则不足。禁止串数 |
| ⑳SOP 门禁 | 框架阈值 vs 事实 | 框架内置为对照结构；事实引用①②③⑤⑦⑧⑭ 等已填数据 | 仅当 `sop_is_decision_gate=true` 才作裁决 | 无事实则状态为源数据不足 |
| ㉑立项检查清单 | 立项前后、商探后台 | 手工；商探/后台官方导出 | — | 源数据不足 |
| ㉒产品定义与VOC | 痛点-机会、定义项 | 手工；卖家精灵/Sorftime 评论导出 | ⑦ 的差评可转录到 VOC，不得反向编造 | 源数据不足 |
| ㉓互补档案 | 互补品类摘要 | 该品类自己的源（同样走适配器，禁止写入主体表） | — | 未指定互补品类则空档案 |

## user-sif 工具与本表的关系（已连接的 37 个工具）

选品报告主路径（按需调用，用 `returnFields` 收窄字段以节省额度）：

- `query_quota`、`sif_catalog`（0 点）
- 市场/关键词：`market_get_keyword_root_competitors`（首次竞品发现默认工具）、`market_discover_competitors`（已有集合后的格局深挖，禁止当作首次发现）、`market_get_keyword_demand`、`market_get_keyword_history`、`market_get_keyword_root_trend`、`market_get_keyword_competition`、`market_get_keyword_snapshot`、`market_get_monitored_keywordlist`、`market_screen_keyword_opportunities`、`market_assess_keyword_promotion`、`market_get_asin_profile`、`market_get_asin_keyword_signals`、`market_get_asin_aba_footprint`、`market_estimate_profit_threshold`
- 运营：`ops_get_asin_sales_list`、`ops_get_asin_sales_trend`、`ops_get_asin_traffic_trend`、`ops_get_asin_traffic_trend_detail`、`ops_get_listing_keyword_distribution`、`ops_get_listing_traffic_overview`、`ops_get_listing_traffic_structure`
- 广告：`ads_get_ad_group_keyword_breakdown`、`ads_get_ad_group_traffic_trend`、`ads_get_asin_ad_feature_profile`、`ads_get_asin_ad_historical_feature_profile`、`ads_get_asin_ad_structure`、`ads_get_asin_ad_traffic_trend`、`ads_get_asin_ad_window_feature_profile`、`ads_get_asin_campaign_changes`、`ads_get_asin_campaign_contribution_overview`、`ads_get_campaign_contribution_breakdown`、`ads_get_campaign_structure`、`ads_get_campaign_traffic_trend`
- 其他：`analyze_traffic_anomaly`、`ping`

`analyze_traffic_anomaly` 仅在用户明确询问流量下跌原因时使用，不是本选品报告的默认步骤。

广告类工具主要用于⑥的「广告结构摘要」，以及在用户要求时补充竞品投放拆解；它们不能替代站内词库或 Google 趋势。
