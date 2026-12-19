---
name: 用代理理解代码库
description: 需要用自然语言搜库、从精确到宽泛提问、用 Explore 子代理控上下文，或先探索再改代码时使用。
---
## 何时使用

要在陌生或庞大代码库里建立心智地图：找符号、理清支付失败流、画架构图，或在改代码前先摸清现有模式。

## 步骤

1. **用自然语言代替死记正则。** 过去搜大库靠记 regex 或专用工具；现在可描述目标，让代理用工具找。了解工具机制能问得更好、结果更准。
2. **精确匹配用 grep 系工具。** 找函数名、变量等精确串时，代理可用 grep，并构造更复杂 regex 或词边界匹配。Instant Grep 在大库上可显著快于 ripgrep。这些由产品自动提供，聊天时底层会用，无需你手工配置。
3. **不知确切符号时按含义搜，再与 grep 组合。** Agent 可按语义找相关文件，再用 grep 追精确引用。
4. **按「特定 → 宽泛」选择问法。** 知道目标就从精确开始；探索陌生领域再放宽。例（Ask）：「Find all files that import from our PaymentService and show me how they handle the PaymentFailedError.」——代理常先 grep `import.*PaymentService`。宽泛例：「How does our application handle failed payments? Walk me through the error flow from the checkout form to the error message the user sees.」——常先「Search codebase」，再 grep 补细节。
5. **善用 Explore 子代理控上下文。** 内置 Explore 在父代理之外的独立上下文窗口、用更快模型并行多路搜索，只把发现交回主对话，避免主会话膨胀。通常代理会自行调用；也可直接要求使用。搜很多文件会产生大量上下文——子代理只返回结论，有助于聚焦。
6. **大库可要架构图。** 例：要 Mermaid 图展示支付数据流（结账表单、API、支付服务、Stripe）。利于入职、文档、设计评审，也能暴露过度依赖或意外路径。
7. **先理解再改——对抗常见失败。** 未理解就改，代理可能新建已有工具函数，或用与仓库不一致的模式。改前先探索：「Before making any changes, show me how our existing form validation works. What patterns do we use, and where are the shared validators?」代理会按字面执行；你不提供意图时它靠判断——跟现有模式的改动，先理解再点名要什么，结果更稳。

## 验证

- 精确问题是否触发了精确搜？宽泛探索是否先语义再 grep？
- 大范围搜索是否借助 Explore / 子代理，主对话是否仍可读？
- 改代码前是否已问清现有模式与共享组件？

## 注意

- 编码代理按字面执行；缺意图时会「尽力猜」，不一定符合仓库惯例。
- 搜库本身会填满上下文——关注窗口占用。

## 来源

- 课程：Coding Agents
- 课节：Understanding your codebase
- 官方链接：https://learn.grok.com/learn/course/coding-agents/coding-agents/understanding-your-codebase
