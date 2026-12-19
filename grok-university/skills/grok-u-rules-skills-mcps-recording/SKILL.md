---
name: 规则技能与 MCP 录播
description: 观看或回顾 Rules, Skills, and MCPs 录播、要分层配置规则技能钩子与工具时使用。
---

## 何时使用

用规则/技能/Hooks/MCP 让结果可重复；计划前置避免长构建卡住。

## 步骤

1. **规则三级：** Team（常管理员，如安全）；Project（`.cursor`）；User（语气、简洁、文件长度等偏好）。
2. **规则常开宜短。** 每提示都占上下文。限强制项；忽略则迭代——常让代理写短规则更好。说「要做什么」优于只说「不要」。
3. **技能按需加载可详。** 代理决定何时适用；给可工作例子并链 markdown 文档，勿整份拷入。勿随意加技能——罕用技能可能被误拉。
4. **技能可跨编码代理移植**（Cursor、Grok Build、Claude Code、Codex）；拷进 `.cursor` 即可；有 create-skill。
5. **Hooks 总跑。** 在文件编辑或 shell 等生命周期事件触发：格式化、拦密钥、跑 npm audit——把评审前移，CI/Bugbot 在 PR 上少标。
6. **MCP 给工具。** GitHub 处理 PR 评论、工单、Slack；讲者最大胜：可观测性——Grafana/Sentry + 代码库，从客户 request ID 到 bug。
7. **先计划。** Plan mode 构建前问澄清；简短规格引出更多问题。用户规则可要求保持实现计划、标进度、记已试过什么，避免修了又引入。
8. **标准使结果可重复。** 有规则技能时现场构建几乎与早先一致；无则每次可能不同应用甚至不同框架；标准也带到并行云代理。

## 验证

规则是否仅强制项？技能是否有例子与链接？Hooks 是否拦密钥？

## 注意

- 规则写「不要」清单易被忽略——改写为正向做法。

## 来源

- 课程：Rules, Skills, and MCPs
- 课节：Watch the recording
- 官方链接：https://learn.grok.com/learn/course/rules-skills-and-mcps/watch-the-recorded-webinar/watch-the-recording
