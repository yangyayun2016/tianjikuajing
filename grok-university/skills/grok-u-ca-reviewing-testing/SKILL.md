---
name: 审阅测试与拆分可审提交
description: 需要自审分支、把大改动拆成语义提交、用 Agent Review / Bugbot，或用测试与云代理放大验证时使用。
---
## 何时使用

代理产出大量代码后，要保持与手写相同的合并标准：自审、可审的提交历史、自动化评审与可验证目标。

## 步骤

1. **坚持同一质量条。** AI 代码可能看起来对、能编译、过你写的测试，仍漏边界、有安全问题或重复别处已有逻辑。合并标准不因作者是代理而降低。
2. **边看边停。** Diff 实时显示；跑偏就 Stop（或 Cmd/Ctrl+Shift+Backspace）改方向；大纠偏则撤销并 refining 计划（见开发功能课）。
3. **用 @Branch 做整分支自审。** 「review the changes on this branch」或「what am I working on right now?」可跨文件抓问题。例：对照 `PricingService.ts` 模式查 bug、缺错误处理、不一致。也可问「评审会问什么？PR 描述该补什么上下文？」
4. **迭代时自由构建，定稿后拆成小语义提交。** 大单提交难审。流程：一切可用后让代理整理历史——重置到 main、通读改动、规划逻辑序列、写清晰说明、校验最终 diff 与原始一致。可做成 `/rework-commits` 技能；课内给出完整 SKILL 要点：无未提交改动；已 rebase 到 main；保存恢复点与 `/tmp/original-diff.patch`；`git reset main`；先库表、后后端、再前端的 TODO；优秀提交说明；校验后清理；失败则告知并给原 hash。git 命令前加 `GIT_EDITOR=true` 以免卡住。
5. **用产品内 Agent Review。** 任务结束后 Review → Find Issues；或在 Source Control 对 main 跑 Agent Review。
6. **PR 上用 Bugbot。** 推送时自动审，结合与其余代码的连接找会进生产的逻辑错误（空指针、竞态、缺错误处理、安全），不同于只抓格式的 linter。可提议修复；开 autofix 时可从评论直接提交。也可用额外规则定制（见定制课）。
7. **给可验证目标。** 测试抓行为回归；类型抓结构；lint 抓风格与模式。类型语言 + 覆盖 + lint 让你更敢委派。
8. **让代理写测试并补基础设施。** 例：为折扣 API 写集成测、为结账折扣写 e2e，并匹配现有模式。好提示还包括：规划 e2e 场景、用现有基础设施建集成测、找未覆盖边界、为已修 bug 写回归。也可让它从零搭 Playwright 等。
9. **云代理做清单活与规模化试边。** 描述任务与上下文 → 克隆开分支 → 自干并开 PR → Slack/邮件/网页通知 → 你审合并。适合顺手记的修 bug、补测、文档、重构。可并行多云代理试折扣类型、非法输入、叠加、边界值；各开分支回报，再把失败收成可本地复现用例。
10. **加速反馈环。** 代理一多，瓶颈常是测慢、类型/lint、CI。测 10 分钟且 10 代理并行≈两小时等待。提速测套件、砍依赖、优化 CI、加快类型与构建——这些投入会在每次会话复利。可让代理 profile 最慢测试、审计未用依赖；范围清、可验证，正是代理擅长处。

## 验证

- 自审是否在请人看之前完成？提交是否小而语义化？
- 是否有测试 / 类型 / lint？PR 是否经过 Agent Review 或 Bugbot？
- 你是否理解改动？过大是否已拆？通过的测试是否在测「对的行为」？

## 注意

- **常见失败：测试通过≠正确。** 可能只测了 happy path 或测错行为。
- 太大难审的变更，对人与代理都应拆小。

## 来源

- 课程：Coding Agents
- 课节：Reviewing and testing code
- 官方链接：https://learn.grok.com/learn/course/coding-agents/coding-agents/reviewing-and-testing-code
