---
name: 云代理讲座要点清单
description: 需要按 Cloud Agents 讲座笔记快速对照规划、并行、审 PR、自动化五件套与环境设置时使用。
---
## 何时使用

需要按 Cloud Agents 讲座笔记，把「本地规划、云端构建、并行、审 PR、自动化、环境」落成可执行检查，而不是只记标题。

## 步骤

1. **本地规划，云端构建。** 来回澄清与设计用本地代理；较长构建交给云代理。只交 straightforward、non-ambiguous、verifiable 的任务，例如依赖升级、补测试、语言迁移，以及 bug 分诊、文档更新、PR 审阅等可重复杂务。
2. **并行时依赖独立 VM。** 每个云代理有自己的虚拟机与全新 checkout，即使工单碰同一文件也不必先准备 Git worktree。重叠修复留给合并队列或冲突解决。
3. **合并前检查工作。** 托管云代理可录制自己使用改动的视频并挂到 PR；你也可以接管 VM、审 diff，或把工作拉回本机。自托管代理不能录这些视频；若模型录像不稳，用技能要求「总要录一条」。
4. **打开两类内置安全代理。** Per-PR 审阅跑预设检查加你的自定义说明，并可在授权后评论或发 Slack。定时漏洞扫描按你设定的时间扫整库。
5. **自定义自动化写齐五部分。** 触发（cron，或 GitHub / Slack / Teams / Sentry / Linear / PagerDuty 事件，或任意 webhook）、指令（给仓库 skill 打标签很合适）、模型、memories（可读写的 markdown，便于随时间改进）、工具（MCP 与如 Slack DM 的内置动作）。
6. **按 Crawl → walk → run 放权。** 自动化先只评论发现；信任后再让它开修复 PR；再把多条自动化串起来。
7. **每个工作区把环境设一次。** 管理员先启用云代理；代理引导理清依赖并写每次 VM 启动的更新脚本；把本地 `.env` 密钥放进这里并与团队共享。云跑缺本机有的能力时，查云 MCP 设置与更新脚本。
8. **一任务一对话。** 新任务新开代理；长会话更贵且更差。不要为省钱把同一任务拆成多个会话。

## 验证

- 上云任务是否可验证？合并前是否看了视频或 diff？
- 新自动化是否仍停在「只评论」直到信任？
- 是否每个新任务都新开对话？

## 注意

- Session notes 是检查表；录播 skill 含同一方法的展开叙述。

## 来源

- 课程：Cloud Agents and Automations
- 课节：Session notes
- 官方链接：https://learn.grok.com/learn/course/cloud-agents-and-automations-building-a-self-driving-codebase/watch-the-recorded-webinar/session-notes
