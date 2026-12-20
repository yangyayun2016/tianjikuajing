---
name: 信任前先测工作流
description: Skill 或例程要上真实客户/同事前，需要用含边界案例的测试集验收并加人工检查点时使用。
---

## 何时使用

规则与审批守住外达动作后，Skill/例程可扛更多周程；但「成功一次」仍可能在客户/同事前大声失败。短验证优先。

## 步骤

1. **定义用例。** 为已建 Skill/例程写 2–3 个用例，至少 1 个失败/边界。常规输入验日常；边界验不完整/意外到达。每例写一行可快速核对的期望输出。
2. **跑、记漏、加检查点。** 同输入跑；漏的模式指向需改的步。错了代价高（客户消息、共享文件改动）处加人工检查点。跑该工作流的例程在通过前暂停；通过后再分享——已见日常与边界才敢对客户。

## 试做与验证

挑 Skill/例程 → 写 2–3 用例含边界与期望 → 跑并记漏、加检查点 → 暂停例程直至通过再分享。

## 注意

- 单次成功 ≠ 可信任自动化。

## 来源

- 课程：Introduction to Grok Bot
- 课节：Test a workflow before you trust it
- 官方链接：https://learn.grok.com/learn/course/introduction-to-grok-bot/stay-safe-and-share-what-works/test-a-workflow-before-you-trust-it
