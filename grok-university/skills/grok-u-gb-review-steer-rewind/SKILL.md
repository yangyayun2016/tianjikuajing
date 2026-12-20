---
name: 审阅纠偏与回退检查点
description: 需要设置 Run Mode、中途 Stop 纠偏、按文件暂停审阅，或用 checkpoint 回退错误方向时使用。
---

## 何时使用

代理又快又可能跑偏：需求中途变、同事新反馈、或选了你不想要的做法。不必整段丢弃重来——早抓、留好的、撤坏的。

## 步骤

1. **三种介入习惯。** Review：读改动。Approve：逐步或自动放行你信任的动作。Rewind：用 checkpoint 回到更早代码状态。也可 Stop 再纠偏。
2. **设 Run Mode。** Settings > Agents > Execution and Approvals。Allowlist：已知命令/MCP/fetch 可不经审；不在名单仍等你批；文件编辑不询问。适合全天信任的测命令，风险动作仍回你。另有 Auto-Review (with Sandbox) 与 Run Everything。在 Allowlist Options 的 Command 列表加测命令等。
3. **中途 Stop 再 steer。** 点 Stop，发新提示说明变了什么、现在要什么。例：改成整值藏在控件后。纠偏是再提示并保留已搜集上下文，不是从零。
4. **在提示里要求暂停审。** 「Build the plan. Stop every time you change a file for me to review.」审前一两文件后：「Continue to the end. Don't wait for my approval.」开头紧控，方向对了再换速度。
5. **接受前读 Changes。** Changes → Last Agent Turn，或结束摘要的 Review。像审 PR：未预期文件、不合命名、删了仍需的代码、改测试糊弄通过而非修代码。
6. **Checkpoint 回退。** 滚到改前那条提示，点 Restore checkpoint（后变 Redo checkpoint）。不确定新库还是小 helper 时：要一种 → 审 → restore → 要另一种。Checkpoint 意在恢复代理改过的文件，**不撤销已跑命令**（如装包）。之后查 Changes 或 git status；盘上仍有编辑则在 Changes/Git 丢弃。

## 试做与验证

- 发小改请求，未完成就 Stop；用「每次改文件先停给我审」更新方向；审首文件后让它跑完。
- Changes Last Agent Turn 确认无惊喜文件；Restore checkpoint；确认代码回到改前，残留则丢弃。

## 注意

- Checkpoint ≠ 撤销副作用命令。
- Run Everything 几乎不问——仅在你真信任时用。

## 来源

- 课程：Getting Started With Grok Build
- 课节：Review, steer, and rewind the agent's changes
- 官方链接：https://learn.grok.com/learn/course/getting-started-with-grok-build/work-with-an-agent/review-steer-and-rewind-the-agents-changes
