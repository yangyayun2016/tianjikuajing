---
name: 认识 Bot 团队讲座要点
description: 需要按 Meet Grok Bot 讲座笔记对照角色、插件、技能与例程时使用。
---

## 何时使用

需要按「认识 Bot 团队」讲座要点，检查人设、路由、插件、Skill、例程、动作规则与 Bot/Build 分工。

## 步骤

1. **按人设思考，而不是按零散任务。** 给 Bot 角色并允许互委派。后端 Bot 即使接从未见过的新仓库，也可跨项目保持记忆与人设。
2. **经主管路由；要控时再 @。** 像群聊一样在消息里 @ Bot。主管只拉需要的 Bot。讲者没有团队规模硬规则：她的舒适上限大约是演示团队规模；有人跑 12–15 个。
3. **插件优先，缺口用电脑。** 从插件页连接 Gmail、Slack、HubSpot、GitHub、Datadog 等，可含同一类多账户。没有插件或 MCP 时，Bot 可在远程 VM 上用电脑；用 Teach a task 演示工作流并收成 Skill。
4. **Skill 简单可分享。** 名称、描述与指令即可；可发布给同事，也可从 Grok Build 带来。
5. **例程按日程或事件。** 可在固定时间、消息到达或事故触发时运行。Bot 有时会自提议例程并先征得你同意。
6. **动作设置决定何时先问。** 可让 Bot 检查每个动作，或写「对外供应商邮件先问」等具体规则；新用户的 once / always / never 提示会累积成规则。
7. **纠正会带走。** 记忆存在 S3；可回忆一两周前的工作。QA Bot 若漏了 PR 项，问过之后会补上。新任务预期要带一阵。类人情节记忆是目标，不是当前功能。
8. **Grok Bot 负责编排；Grok Build 看代码。** PR 可在 Build 或 GitHub 审；实现跑在 Build 云代理；Open in Grok Build 显示陆续出现的 diff。

## 验证

是否有主管路由习惯？外发规则是否明确？新任务是否预期需要人带一阵？

## 注意

- 不要假设跨月自动记得一切。

## 来源

- 课程：Meet Grok Bot: Your Team of AI Agents
- 课节：Session notes
- 官方链接：https://learn.grok.com/learn/course/meet-grok-bot-your-team-of-ai-agents/watch-the-recorded-webinar/session-notes
