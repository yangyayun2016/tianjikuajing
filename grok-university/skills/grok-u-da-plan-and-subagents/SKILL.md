---
name: 启动前写计划与子代理
description: 需要写含文件边界的计划、创建审查子代理、沉淀 dispatch 技能，并在 Plan 模式先演练拆分时使用。
---
## 何时使用

并行代理都按你给的计划干活。清晰计划变成三份有用工作；含糊计划让三个代理各猜各的，审阅全在和解冲突。启动前一点设置，让目标、标准与边界一致。

## 步骤

1. **写可 @ 的计划文件。** 让代理写 `.cursor/plans/<feature>.md`，含：目标与完成标准；各部分（数据/API/UI）；**每部分拥有的文件**；有依赖时的顺序；完成前检查。文件列表最关键。例：目标=可保存搜索且新测试通过；Data 拥有 migrations 与 model；API 拥有 routes；Screens 拥有 SearchBar；Checks=测试+lint。有议题跟踪 MCP 时可从议题起草计划。
2. **用 `/create-subagent` 做专用子代理。** 例：`/create-subagent Name it rules-reviewer. A reviewer that checks each change against our project rules and flags missing tests.` → `.cursor/agents/rules-reviewer.md`。技能给步骤；自定义子代理是**独立上下文窗口**的整岗代理，做完汇报。并行时在计划里加「每处改动送审查员」。子代理文件可进仓库像代码一样改进。
3. **把拆分沉淀为项目技能 `dispatch-subagents`。** 协调器需统一答案：怎么拆、文件归属、共享文件怎么办、何时叫审查员。`/create-skill` 要求：读计划；拆成可并行部分；每部分独立文件列表、禁止两部拥有同文件；需要改共享文件则写入 `.cursor/plans/shared-changes.md` 且不直接改；同文件则停下问你；合并前每部分送 rules-reviewer。打开技能查三点：文件不重复；有同文件策略；审查在合并前。
4. **先 Plan 演练、不改代码。** Shift+Tab 进 Plan：`@resolve-dispute.md How would you split… List the parts and files only. Don't start any subagents or edit files.` 确认 Changes 无改动。需要同文件时在提示里要求 isolation。
5. **父代理模型覆盖所有子代理。** 子代理无独立模型设置。Auto 开着可不挑；Teams/Enterprise 可用 Optimize For（Balance / Intelligence）。无 Optimize For 时关 Auto，为父代理选匹配计划最难点的模型。

## 试做与验证

- 写 backlog 计划文件（目标、部分、文件、检查）。
- 创建 rules-reviewer 并确认指令文件。
- 计划加审查步；确认每部分可独立完成、无文件重叠。
- 创建项目技能 dispatch-subagents；Plan 模式只列拆分、确认用技能、无文件改动。

## 注意

- 产品不阻止两子代理改同文件——靠计划与 isolation。
- 一两次任务可提示里描述拆分；常拆才做成技能。

## 来源

- 课程：Directing Agents
- 课节：Set up a plan and subagents before you launch
- 官方链接：https://learn.grok.com/learn/course/directing-agents/run-work-across-agents/set-up-a-plan-and-subagents-before-you-launch
