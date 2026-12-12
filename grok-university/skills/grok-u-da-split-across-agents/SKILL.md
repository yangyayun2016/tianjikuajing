---
name: 选择跨代理拆分模式
description: 需要在流水线、协调器并行子代理、或每部分新开代理三种模式中选型，并避免并行改同一文件时使用。
---
## 何时使用

大功能单代理逐步等；许多功能可拆成可同时推进的部分（数据、API、UI）。只有拆得好，多代理才并行得起来。

## 步骤

1. **依赖步骤用流水线（pipeline）。** Agent1 → Agent2 → Agent3，后者依赖前者结果。用 @ Chats 把上文传给下一代理。例：Agent1 查清根因；Agent2 @Agent1 写修复；Agent3 @ 两者更新测试与 changelog。各代理窗口聚焦，无人重复研究。
2. **独立部分用协调器（coordinator）。** 一代理规划并交给子代理：数据 helper、API、UI 可并行；各有独立上下文窗口。子代理默认共享 checkout；可能改同一文件时要求 isolation（各 Git worktree）。你审总结果。提示例：「Build the saved searches feature. Split it into a data helper, an API, and the screens, and hand each part to a subagent.」
3. **小而清晰的部分：每部分新开代理。** 你自己开多个代理，跳过协调器搭建；适合边界清楚、你想直接控每段的小块。
4. **用表选型。** 每步需要上步结果 → Pipeline。可同时推进 → Coordinator。小而定义清 → 每部分新代理。真实功能常组合：先一代理定共享类型/API 合约，再协调器并行路由、UI、测试。一两文件的改动：专注单代理往往快过规划与合并子代理分支。
5. **拆分使各部分不碰同一文件。** 并行最佳条件是文件不相交；同文件易冲突，审阅变拆线。按层、组件或功能区拆，各给文件列表。必须共享文件则改流水线或并成一部分。例：数据拿迁移与模型；API 拿路由；屏幕拿新组件——两子代理都改同一路由会各写一版，要手合并。

## 试做与验证

- 列出 backlog 各部分；标出依赖与各改哪些文件。
- 选 pipeline / coordinator / 每部分新代理。
- 若全部串行依赖 → pipeline；若并行部分改同文件 → 合并、改顺序或计划 isolation；若只有一部分 → 换更大任务。

## 注意

- 不是每个任务都该拆。
- Grok Build 不会阻止两子代理改同文件——要靠你的拆分或 isolation。

## 来源

- 课程：Directing Agents
- 课节：Choose how to split a task across agents
- 官方链接：https://learn.grok.com/learn/course/directing-agents/run-work-across-agents/choose-how-to-split-a-task-across-agents
