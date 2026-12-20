---
name: 用规则技能命令定制代理
description: 需要用规则固化常驻约定、用技能加载专用流程、用 MCP/CLI 接外部工具，或把高频流程做成 / 命令时使用。
---
## 何时使用

代理很聪明，但不知道你们怎么写软件、爱用什么工具、业务上下文是什么——要用规则与技能像带新同事一样定制。

## 步骤

1. **两层定制对齐入职。** Rules：他们应永远知道的事。Skills：相关时才拉取的专用知识。
2. **Rules = 静态上下文。** 存在 `.cursor/rules/` 的 markdown，每段对话开头都看见。好规则短、具体、指向示例而不是整份粘贴。例：列出 `npm run build|typecheck|test`；ES modules 与解构 import；组件结构见 `components/Button.tsx`；改完系列后要 typecheck；API 路由在 `app/api/`。适合：构建/测试命令、代码约定、权威示例指针、护栏（勿改文件、勿用模式）。
3. **规则里避免什么。** 不要整份风格指南——用 linter，规则应补充工具而非取代。不要罗列所有命令——代理已知常见工具，只加项目特有。从简开始：规则每对话都占上下文；仅当代理反复犯同一错再加，并保持短。规则进 git，全队受益。
4. **Skills = 动态上下文。** `SKILL.md` 可含领域知识、工作流、可执行脚本；代理按任务决定是否加载。例：Deploy to staging——build → test → deploy:staging → 查 health → 汇报。对比：规则每对话加载、常驻约定、总占上下文；技能仅相关时加载、专用工作流、调用时才占满。
5. **MCP 接外部工具。** 如 Slack、Datadog、Sentry、数据库、Figma；在 Marketplace 浏览。按需暴露上下文与动作。
6. **CLI 也是能力。** `gh`、`aws`、`kubectl`、`docker` 等已装即可用。可用规则指向：「GitHub 操作用 `gh`」「对象存储用 `aws s3`」。调试时可「用 gh 查此 PR 的 CI 为何失败」。
7. **高频流程做成可 / 调用的技能。** 例 `/pr`：看 diff → 写说明 → commit/push → `gh pr create` → 回 PR URL。其他：`/fix-issue [n]`、`/review`、`/update-deps`（逐个更新并跑测）。进 git 全队可跑。
8. **用前后对比检验。** 团队用 Next.js + Tailwind + Vitest：无规则时代理可能用 Jest、CSS modules、API 乱放；三条短规则后默认跟团队约定，不必每对话纠正。

## 验证

- 规则是否短、有示例指针、且仅覆盖反复出错点？
- 偶尔才用的流程是否放在技能而非规则？
- 团队是否共享 git 中的规则/技能？MCP/CLI 是否按工作流需要连接？

## 注意

- **常见失败：规则过度工程。** 太多规则耗上下文且可能迷惑代理。偶尔需要的放技能。规则应是团队持续更新的共享产物，保持最小高质量。

## 来源

- 课程：Coding Agents
- 课节：Customizing agents
- 官方链接：https://learn.grok.com/learn/course/coding-agents/coding-agents/customizing-agents
