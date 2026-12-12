---
name: 云代理录播：本地规划云端构建
description: 观看或回顾 Cloud Agents and Automations 录播、要把长构建交给云代理并并行开工时使用。
---
## 何时使用

观看或回顾录播后，要把「本地规划、云端构建」落到仓库：并行云代理、合并前检查、安全代理、自定义自动化。官方 Watch 课节几乎无正文（含 Cursor→Grok Build 更名提示）；方法来自公开录像字幕与配套 Session notes。

## 步骤

1. **本地规划，云端构建。** 来回规划用本地代理；较长构建交给云代理。适合明确、无歧义、可验证的活：依赖升级、补测试、语言迁移，以及分诊、文档、PR 审阅等重复杂务。
2. **并行不撞车。** 每云代理独立 VM 与全新 checkout；同文件票也不必先搞 worktree。重叠留给合并队列或冲突解决。
3. **合并前检查。** 托管云代理可录自己使用改动的视频挂到 PR；可接管 VM、看 diff 或拉回本机。自托管无视频。有的模型录像不稳——可用技能要求「总要录一条」。
4. **内置两类安全代理。** Per-PR 审阅（预设检查 + 自定义说明，可评论或 Slack）；定时全库漏洞扫描。
5. **自定义自动化五件套。** 触发（cron，或 GitHub/Slack/Teams/Sentry/Linear/PagerDuty，或 webhook）+ 指令（可 @ 仓库 skill）+ 模型 + memories（可读写 markdown，随时间改进）+ 工具（MCP + 如 Slack DM 的内置动作）。
6. **Crawl → walk → run。** 先评论发现 → 信任后开修复 PR → 再串联自动化。
7. **每工作区环境设一次。** 管理员先启用云代理；代理引导写每次 VM 启动的更新脚本；本地 .env 密钥放这里，团队共享。云跑缺本机有的东西时查云 MCP 与更新脚本。
8. **一任务一对话。** 长会话更贵且更差；不要为省钱把同一任务拆成多个会话。

## 验证

任务是否「明确可验证」才上云？合并前是否看过视频/diff？自动化是否先评论再开 PR？

## 注意

- 录播音频若说 Cursor，按 Grok Build 同一工作流执行。

## 来源

- 课程：Cloud Agents and Automations
- 课节：Watch the recording
- 官方链接：https://learn.grok.com/learn/course/cloud-agents-and-automations-building-a-self-driving-codebase/watch-the-recorded-webinar/watch-the-recording
