---
name: 规则技能 MCP 讲座要点
description: 需要按 Rules Skills MCPs 笔记分层配置常驻规则与按需技能时使用。
---

## 何时使用

需要按讲座把规则、技能、Hooks 与 MCP 配成可重复标准，并先计划再建。

## 步骤

1. **规则分三级。** Team 规则常由管理员设人人必须遵守的安全实践；Project 规则在仓库 `.cursor`；User 规则放语气、简洁、文件长度等个人偏好。
2. **规则常开，所以要短。** 规则每提示都占上下文。只留强制项。若代理忽略，就迭代；常让代理写短规则比手写更好。告诉它要做什么，而不只列不要做什么。
3. **技能按需加载，因此可以更详。** 代理决定何时适用。给可工作例子，并链接 markdown 文档，而不是整份拷入。不要随意加技能：罕用技能可能被误拉。
4. **技能可在编码代理间移植。** 适用于 Cursor、Grok Build、Claude Code、Codex；拷进 `.cursor` 即可用；可用 create-skill 生成。
5. **Hooks 总是运行。** 在文件编辑或 shell 等生命周期事件触发，可格式化代码、拦密钥或跑 npm audit，把评审前移，让 CI 与 Bugbot 在 PR 上少标。
6. **MCP 把你的工具交给代理。** 连接 GitHub 处理 PR 评论，以及工单与 Slack。讲者最大胜在可观测性：Grafana 或 Sentry 加上代码库，可从客户 request ID 追到 bug。
7. **先计划，避免长构建卡住。** Plan mode 在构建前问澄清；简短规格引出更多问题。用户规则可要求保持实现计划、标记进度、记录已试过什么，避免修了又引入同一 bug。
8. **标准让结果可重复。** 有规则与技能时，现场构建几乎与早先一致；没有则每次可能不同应用甚至不同框架。同一套标准也带到并行云代理。

## 验证

无标准再跑是否发散？有标准是否收敛？罕用技能是否已清理？

## 注意

- 只写「不要」清单的规则更容易被忽略。

## 来源

- 课程：Rules, Skills, and MCPs
- 课节：Session notes
- 官方链接：https://learn.grok.com/learn/course/rules-skills-and-mcps/watch-the-recorded-webinar/session-notes
