---
name: 模型选型讲座要点
description: 需要按 Model Selection 笔记快速对照成本、路由器与提示落地时使用。
---

## 何时使用

对照模型选型与 Token 效率讲座，做日常用量卫生与提示接地。

## 步骤

1. **为进出模型的 token 付费。** 读文件与跑 grep 等代理动作大体免费。输出（含推理）比输入贵；提供商缓存让重复输入便宜得多。
2. **每任务新开聊天。** 模型轮间不记得，harness 每轮重喂上下文。接近上限会压缩；聊数月会丢细节。用 @ 把新聊天指向旧聊天。
3. **没有通吃模型。** 录制时讲者对例行与范围清楚的工作用成本有效模型；宽重构与复杂 bug 留给更贵模型；Plan mode 可花前沿推理模型。查 cursor.com/evals，排名按月变化。
4. **只在值得时升高 effort。** 高于 high 收益递减；课内 eval 显示 extra high 相对 high 无增益，max 约 $13/任务而分数近似 high。
5. **Fast mode 不加快模型。** 只是插队缩短首 token 时间；部分模型可贵 2–5 倍。非关键速度用 standard。
6. **让 Cursor router 代选。** Balance 为推荐。管理员可软默认或硬默认锁定 router。
7. **计划一击并接地提示。** 点名文件、行号、错误类型；一轮一任务；用测试或成功标准定义完成；只贴需要的日志行。含糊提示可能比接地提示贵数量级；舵不动就新聊天重来。
8. **常驻上下文保持小。** 规则每轮都发，宜短；冗长流程放技能（相关才读）。修剪不用的 MCP。
9. **用侧聊与指针护窗。** 侧聊借用父上下文但不打断、不填父窗；@ 聊天以指针到达，不是整段拷贝。

## 验证

是否每任务新聊？规则是否偏短？Fast/高 effort 是否仅必要时开启？

## 注意

- 课内倍数与美元数为讲者示例，不作通用报价。

## 来源

- 课程：Model Selection and Token Efficiency
- 课节：Session notes
- 官方链接：https://learn.grok.com/learn/course/model-selection-token-efficiency/watch-the-recorded-webinar/session-notes
