# Amazon 综合维度市场调研报告技能包

版本 **1.0.0**（2026-12-04）。用于生成与「气炸锅风格」26 表综合维度市场调研报告相同输出格式的 Excel，并预留卖家精灵、Sorftime、`user-sif`、Google Trends、PatSnap / 智慧芽的接入方式。

本压缩包可直接放入技能库使用。默认**不要**自动安装到某个机器人；由使用者自行放置。

## 安装

1. 解压后应得到 `amazon-selection-research-report/SKILL.md` 位于技能根目录。
2. 把整个 `amazon-selection-research-report/` 文件夹复制到你的技能库（例如 Cursor / 助手的 skills 或 workflows 目录）。
3. 不要把密钥、cookie 或登录文件放进该目录。

## 环境要求

- Python 3.10+（已在 3.13 验证）
- `openpyxl`（构建 Excel 所必需）

```bash
pip install openpyxl
```

无需其他付费 SDK。MCP 调用由已连接的助手工具完成，构建脚本只解析已保存的响应或官方导出。

## 今天已连接 / 未连接的内容（2026-12-04）

| 来源 | 状态 |
|---|---|
| `user-sif`（私有 SIF MCP，含广告与市场工具） | 已连接，优先使用。不要默认改走 MyLevis Hub 公共 SIF。 |
| 卖家精灵 / SellerSprite | 无 Cursor 插件。使用官方 Excel/CSV 导出，或等待日后 MCP。 |
| Sorftime | 无 Cursor 插件。使用官方导出。 |
| Google Trends | 使用官方 CSV。不要把非官方抓取（含 pytrends）当作默认来源。预留未来 MCP 接口。 |
| PatSnap / 智慧芽 | 无 Cursor 插件。使用官方检索报告。 |

## 如何生成一份报告

1. 准备规范化 JSON（结构见 `scripts/schema.json`；示例见 `examples/sample-input.json`，该示例为虚构数据）。
2. 按 `SKILL.md` 收集 `user-sif` 响应和官方导出，用 `scripts/adapters/` 合并。
3. 运行构建脚本：

```bash
python3 scripts/build_report.py \
  --input path/to/merged.json \
  --output path/to/综合维度市场调研报告.xlsx \
  --assets-dir path/to/images \
  --print-status
```

生成空模板：

```bash
python3 scripts/build_report.py --template-only \
  --output templates/综合维度市场调研报告-模板.xlsx
```

4. 交付 xlsx，并说明哪些表已填写、哪些为「源数据不足」。

## 规则（务必遵守）

- **禁止编造数字。** 没有连接器或文件数据时，保留表头并标注「源数据不足」。缺失不是 0。
- 价格口径与市场口径必须区分；不得混合两个产品的数字。
- 互补品类数字必须标注该品类，并放在互补区或第⑲⑳㉓表。
- SOP 阈值默认只作对照，除非使用者明确将其作为决策门禁。
- 出处写在「目录与数据说明」。
- 本仓库不包含密钥、API key、token 或登录凭据。

## 目录结构

```
amazon-selection-research-report/
  SKILL.md
  README.md
  VERSION
  CHANGELOG.md
  references/excel-schema.md
  references/data-source-map.md
  references/mcp-adapters.md
  templates/综合维度市场调研报告-模板.xlsx
  scripts/build_report.py
  scripts/schema.json
  scripts/adapters/
  scripts/tests/
  examples/sample-input.json
```

## 测试

```bash
python3 -m unittest discover -s scripts/tests -v
```

## 许可证与范围

本包只提供报告结构、构建器与适配器契约。它不会替你登录第三方网站，也不会在文件里保存凭据。
