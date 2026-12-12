---
name: 编码代理方法串起来做功能
description: 需要在陌生仓库端到端交付功能时，按探索→计划→构建→调试→审测→沉淀规则的闭环执行。
---
## 何时使用

加入不熟的电商等代码库、要在周期内交付如结账折扣码的功能：必须先探索再构建、先计划再编码、先测试再发布、先审再合并。

## 步骤（课内端到端例：结账加折扣码）

1. **理解代码库（Ask）。** 改前摸清结账：「walk me through how checkout works… data flow from the cart to payment confirmation。」跟进：「How does pricing work in `PricingService.ts`? Where would a discount apply?」综合搜库技巧追路径并摘要。
2. **计划功能（Plan Mode，Shift+Tab）。** 产出可编辑计划：如 DiscountService 校验、改 `calculateTotal` 接受可选折扣、OrderSummary 输入、`/api/discount/validate`，以及迁移、服务、计价、UI、路由、测试等任务。删掉首轮过野心的步骤，聚焦核心流：应用码 → 算折扣 → 摘要展示 → Build。
3. **调试失败边界。** 例：百分比与固定额叠加因应用顺序不同总价不同。用 Debug Mode 或要求找根因：「Find out why and fix the ordering… Show before and after values at each step.」坚持找原因，不修症状。
4. **审与测。** 推送前自审：查 bug、缺错误处理、边界、与现有模式一致性、评审会标什么。若有云代理，可并行测 unicode 码、过大折扣、并发使用等，回报覆盖与缺口后再合并。
5. **沉淀规则。** 本功能学到：百分比折扣应先于固定额，使结果与输入顺序无关；总额不得低于 $0；权威模式见 `PricingService.ts`。写入规则，下次代理默认知道。

闭环：探索 → 计划 → 构建 → 测试 → 调试 → 审阅 → 捕获知识。工具与模型会变，与编码代理协作的核心技能会复利。

## 验证

- 是否在改代码前完成结账/计价心智图？
- 计划是否可编辑且首轮范围克制？
- 失败测试是否找到根因（如折扣顺序）并有前后证据？
- 新约定是否写入规则供后续对话使用？

## 注意

- 现实节奏下仍要走完探索与计划，不要直接「写折扣码」。
- 云代理补边是增强，不能替代你对核心逻辑的理解。

## 来源

- 课程：Coding Agents
- 课节：Putting it all together
- 官方链接：https://learn.grok.com/learn/course/coding-agents/coding-agents/putting-it-all-together
