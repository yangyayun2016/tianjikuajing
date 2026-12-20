---
name: 让 Auto 为任务选模型
description: 需要避免每改手动选型，用 Auto 与 Optimize For（Intelligence/Balance/Cost）按任务路由时使用。
---

## 何时使用

每改手选模型会打断：判断任务、回忆哪模型合适、还要紧跟模型迭代。快重命名与动数据层的重构不需同模型。Auto 代选，你盯任务与结果。

## 步骤

1. **先懂手选规则（对照 Auto 省什么）。** 默认模型起步，失手再换更强；例行用更快模型；含糊或重构用更智能模型。条条都要停下来判断。
2. **让 Auto 选。** 新代理默认 Auto。Teams/Enterprise：模型选择器里 Optimize For——Intelligence / Balance / Cost。Balance 或 Intelligence 按任务类型路由（例行省钱模型、难题更强模型）；Cost 压低花销且不按任务路由。Individual/Pro：无 Optimize For，选择器显示 Auto 与 Fast/Context/Effort/Model。按任务路由也取决于套餐。Balance 权衡智能、速度、成本；Intelligence 把难题送最强。二者比 Cost 更快吃用量。回复默认不显示选了哪模型，除非团队打开；要看就问团队。

## 试做与验证

- 选 Auto；Teams/Enterprise 设 Balance 或 Intelligence；Individual/Pro 记下相关控件。
- 发例行请求与下一个含糊/重构请求；对照各自完成定义比结果。

## 注意

- 不要为打字错误与大重构用同一「最强」默认。
- Cost 模式不按任务路由——省钱但可能能力不足。

## 来源

- 课程：Getting Started With Grok Build
- 课节：Let Auto pick the model for each task
- 官方链接：https://learn.grok.com/learn/course/getting-started-with-grok-build/customize-how-you-work/let-auto-pick-the-model-for-each-task
