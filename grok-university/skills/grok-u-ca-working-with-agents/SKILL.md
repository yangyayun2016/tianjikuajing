---
name: 与编码代理高效协作
description: 需要理解代理 harness（指令、工具、模型）并写出受代码库约束的提示、管理上下文与避免范围膨胀时使用。
---
## 何时使用

用 Grok Build（课内若见 Cursor，即指今 Grok Build；`.cursor/` 路径仍适用）写代码时，要写有效提示、管住上下文，并避免一次要太大的改动。

## 步骤

1. **先认清 agent harness。** Harness 由三部分组成：Instructions（系统提示与规则）、Tools（改文件、搜库、跑终端等）、Model（你为任务选的模型）。不同 harness 调教不同；有的模型更爱调 shell，有的需要更明确指令。Grok Build 目标是支持各前沿模型并尽量优化 harness 与工具。
2. **用受代码库约束的提示，而不是含糊一句。** 含糊例：「Add a user settings page」——代理必须猜布局、组件与样式。更好的约束例：指向 `src/app/profile/page.tsx` 的布局模式；复用 `src/components/ui/Form.tsx`；列出字段（显示名、邮件通知开关、主题下拉 light/dark/system）；用现有 `useUserPreferences`；API 路由跟 `src/app/api/user/profile/route.ts`。代理应跟你的模式，而不是发明新模式。
3. **管理上下文窗口。** 对话会堆积消息、工具调用、文件内容——这是代理的工作记忆且有上限。换任务时开新对话；发现代理犯错也要警惕窗口。若同一功能且早先上下文仍有用，可续聊；若原地打转，即使功能未完也开新会话，并可引用旧对话让代理读 transcript。例：「Continue the auth refactor from Red auth refactor…」
4. **精确文件就 @ 标记；否则用自然语言让它搜。** 最新模型很擅长自己找上下文；知道确切文件就 tag，否则给描述让它找。
5. **识别范围膨胀并拆小。** 常见失败：一次要太大改动却没计划——代理改无关文件、丢焦点。停下，拆成更小块。大功能先做计划与规格（见开发功能课）；首轮对话后，用更小的跟进对话迭代往往更快。

## 验证

- 提示是否引用了现有文件/组件/钩子，而不是只说功能名？
- 换任务或打转时是否新开对话，而不是无限续聊？
- 是否出现无关改动？若有，是否已拆任务或回到计划？

## 注意

- Foundations 课已讲「给强工具并让它在循环里自治」；本课聚焦编码协作策略。
- 不要假设代理「懂你们仓库习惯」——习惯要写进提示、规则或技能。

## 来源

- 课程：Coding Agents
- 课节：Working with agents
- 官方链接：https://learn.grok.com/learn/course/coding-agents/coding-agents/working-with-agents
