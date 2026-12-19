---
name: 上下文变大时新开代理
description: 需要按任务重置窗口，或把进行中任务带着决策摘要迁到新代理时使用。
---
## 何时使用

长聊天堆积每次任务的文件、日志与失败尝试；修完 bug 再要同一代理开功能时，旧上下文可能带偏。用两个习惯保持焦点：新工作开新代理；任务拖长时把活跃任务迁到新代理。

## 步骤

1. **新任务一律 New Chat。** 新代理从你的提示、规则与技能描述起步，没有旧对话。Cmd/Ctrl+N 或点 New Chat。若新任务需要旧聊天的某结果，用 @ 菜单的 Chats 提及，而不是搬整段历史。例：`@CreditBug Use the root cause from this chat to write the fix.`——新代理只读根因再改。
2. **任务中途窗口将满：新开并交代带走什么。** 提及旧聊天，明确要保留的决策、当前状态、剩余事项。新代理没有完整历史，完整日志或已读文件内容可能不在；下一步需要某文件就再次 @。适合长调试已排除若干原因但未找到 bug 时。**只带走活跃任务**；已完成的任务不要提及旧聊天，把不再需要的工作留在后面。
3. **用表选型。**  
   - 开始新任务 → New Chat（旧工作不能带偏）  
   - 中途将满 → New Chat + 提及旧聊天并说明带走什么  
   - 只需早前一个结果 → New Chat + 仅提及该聊天  
   仅当任务相同且上下文仍干净时留在当前线程。

## 试做与验证

- 在用过一阵的聊天点环，记下总 token。
- 若仍有活跃任务：New Chat，@ 旧聊天并说明保留内容。
- 下一个新任务（如 backlog）直接 New Chat，不要续旧聊。
- 各新代理首回后点环，确认远低于旧聊；仍高则看 breakdown。

## 注意

- 完成的任务不要「顺手」塞进新代理提示。
- 迁移会丢冗长细节；关键文件需再次提及。

## 来源

- 课程：Directing Agents
- 课节：Start a new agent when context grows
- 官方链接：https://learn.grok.com/learn/course/directing-agents/give-each-agent-the-right-context/start-a-new-agent-when-context-grows
