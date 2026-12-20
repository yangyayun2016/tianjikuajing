---
name: 选择 AI 辅助或代理优先
description: 需要按任务在行内 AI 辅助与代理优先之间切换，避免一行修复也写长提示或十文件手改时使用。
---

## 何时使用

代理很强，但不是每次最快。一行修复解释可能比手改久；跨 10 文件手改则浪费帮助。按任务选方式，质量可控、力气花在刀刃上。

## 步骤

1. **AI-assisted：你写代码，AI 行内补全。** 建议以弹层出现，Tab 接受，继续写则跳过。适合小而清晰、你已知写什么写哪的改动；你守每一行，AI 省击键与查找。
2. **Agent-first：代理写代码。** 说清应变什么，再审它写的。不选 mode 时代理改文件并跑命令。适合跨多文件与要委派的任务；力气花在请求与审阅。也可只要读与总结不改文件（例：读 suggested-credit 客户端与 v2 路由、跑测、摘要且不编辑——发现仍调废弃 v1）。需要编辑时如 12 文件重命名字段：描述改名，代理找齐更新，你再通读。
3. **每任务四问（是→同行方式）。** 已知确切行？→ AI-assisted。跨多文件或未读过的代码？→ Agent-first。想交出稍后审？→ Agent-first。解释比做更久？→ AI-assisted。选择不永久：可 agent-first 做功能，再 AI-assisted 抛光几行。

## 试做与验证

- 从当前工作挑一件适合 AI-assisted、一件适合 agent-first。
- 自己完成前者（用建议）；后者交给代理。
- 对比体验，记下首任务适合哪边。

## 注意

- 默认「全交代理」或「全手写」都低效；按任务切换。

## 来源

- 课程：Getting Started With Grok Build
- 课节：Choose AI-assisted or agent-first work
- 官方链接：https://learn.grok.com/learn/course/getting-started-with-grok-build/work-with-an-agent/choose-ai-assisted-or-agent-first-work
