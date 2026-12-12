---
name: 用 Multitask 跑任务并审结果
description: 需要用 /multitask 并行子代理、选共享 checkout 或隔离 worktree，并用画布与审查员在合并前验收时使用。
---
## 何时使用

把多部分任务交给协调器，自己去做别的事；注意力放在合并前审总结果。`/multitask` 让子代理并行，而不是排队等。

## 步骤

1. **选运行模式。** 默认 Shared checkout：都改当前工作目录——部分文件不相交且想要一个 diff、无合并步时用；两子代理改同文件可能互相覆盖。Isolated Git worktrees：部分碰同文件或共享接口时要求 isolation；各有分支与工作副本，协调器再合并。跑前 commit 或 stash 无关本地改动，Git 干净才易审总 diff。
2. **干净窗口启动。** New Chat；提及计划。键入完整 `/multitask`（或点 Multitask 按钮）；**避免** `/multi` 后按 Tab 选到 `/multi-model-review`。例：`/multitask @resolve-dispute.md`。协调器读计划、分派、异步跑；子代理完成后回交。若卡在 Waiting for approval 且无 Allow：打开该子代理线程批/取消，或让协调器停并重跑该部分；查 Execution and Approvals，避免安全读/测命令被误挡。同文件依赖时同提示要求 isolation。团队总要 isolation 可写入规则。
3. **用 Canvas 跟踪。** 让协调器在画布显示各子代理状态、模型、文件/合约冲突；完工时更新，免开每个子线程。
4. **合并前四查。** Changes：是否符合计划；若 isolation，查各 worktree 有无残留意外；跑测试与 linter；查跨代理冲突（同函数两种改法）。再后调用上节的 rules-reviewer（`/rules-reviewer check my work` 或白话点名）；将其发现当首轮而非替代你的审阅。通过后让协调器合并各分支或你自行合并；之后产品会清理旧 worktree。
5. **可点名 dispatch 技能。** `/multitask @plan.md Use the dispatch-subagents skill to split the work.`

## 试做与验证

- New Chat + `/multitask`（必要时 isolation + 点名技能）。
- 要画布跟踪状态/模型/冲突。
- 自审 + 测/lint + rules-reviewer；确认符合计划、冲突已处理。缺一块则新代理修/重跑该部分，不要整任务重来。

## 注意

- Tab 补全可能误选 multi-model-review。
- 并行省时的前提是总结果可工作——审阅不可省。
- 回到课程开头：现在代理带着团队技能与规则起步、自己读跟踪器、拆任务而你审一份总结果。下一 backlog 继续；重复指令进技能，工具流进插件。

## 来源

- 课程：Directing Agents
- 课节：Run a task with /multitask and review the result
- 官方链接：https://learn.grok.com/learn/course/directing-agents/run-work-across-agents/run-a-task-with-multitask-and-review-the-result
