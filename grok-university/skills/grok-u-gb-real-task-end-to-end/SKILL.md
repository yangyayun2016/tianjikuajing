---
name: 从提示到批准改动跑通真任务
description: 需要把首个真实任务从 Ask/Plan 经纠偏与审阅做到批准，并把学到的提醒收成规则时使用。
---

## 何时使用

已在邻近小改上练过习惯，现在要把任务本身从首条提示做到批准改动，留下明天可重复的模式。

## 步骤（课内开发者修折扣上限例）

1. **Ask 定向（若不熟）。** 「Where does this billing service calculate discounts? Show me the function… and the constant…」→ `applyDiscount()` 与 `MAX_DISCOUNT_PERCENT=50`。
2. **可跳过计划的情况。** 若答案显示只动一常量、且能说清如何验，可不先 Plan。
3. **写能做完的请求，Auto 选模型。** 「Fix… MAX_DISCOUNT_PERCENT should be 30… Add a test… Done when npm test -- discounts passes.」
4. **跑偏就 Stop。** 代理开始改无关的 `formatInvoiceTotal()` → Stop：「Only change MAX_DISCOUNT_PERCENT and add the test…」
5. **接受前读 Changes 并自跑测试。**
6. **把重复提醒收成规则。** `/create-rule When I ask for a fix, change only what the fix needs…`

力气花在：问题、请求、一次纠正、审阅；代理负责搜、改、跑测。

## 跑你自己的任务

多半不止改一个值：先 Plan，审步骤与文件、模式与范围 → 清 Plan 回默认构建，Auto 选模型。若能说清变什么与怎么验，可跳过计划。始终靠近到能舵，接受前读每一处改动。批准后按常規 commit、开 PR。两句话说不清就拆小任务逐个交。卡住用已练：Stop/steer、checkpoint、Debug。

## 试做与验证

- 本地代理打开首任务库；不熟则 Ask。
- Plan → 审 → 构建；跑偏则舵；Changes + 对照完成定义再接受。
- 把任务中一条提醒做成规则并在 Customize 确认。

## 注意

- 循环：描述结果 → 代理构建 → 你评判。下一件同样跑；等代理时若想交更多，再学指挥多代理。

## 来源

- 课程：Getting Started With Grok Build
- 课节：Complete a real task from prompt to approved changes
- 官方链接：https://learn.grok.com/learn/course/getting-started-with-grok-build/put-it-into-practice/complete-a-real-task-from-prompt-to-approved-changes
