---
name: 模型选型与 Token 效率录播
description: 观看或回顾 Model Selection and Token Efficiency 录播、要控成本选模型与整理提示时使用。
---

## 何时使用

选型与控 token：新聊天、模型档位、effort/fast、router、接地提示、压常驻上下文。

## 步骤

1. **为进出模型的 token 付费；** 读文件/grep 等代理动作大体免费。输出（含推理）比输入贵；提供商缓存使重复输入更便宜。
2. **每任务新聊天。** 模型轮间不记得，harness 每轮重喂。近上限会压缩；聊数月会丢细节。用 @ 把新聊天指向旧聊天。
3. **没有通吃模型。** 录制时讲者例行用成本有效模型（如 Grok 4.7 / Composer 2.5）；宽重构与复杂 bug 留给贵模型（如 Fable）。Plan mode 上可花前沿推理模型。查 cursor.com/evals——排名月变。
4. **Effort 只在值得时升高。** 高于 high 收益递减；课内 eval 显示 extra high 相对 high 无增益，max 约 $13/任务分数近似 high。
5. **Fast mode 不加快模型。** 只是插队缩短首 token 时间；部分 Anthropic/GPT 可贵 2–5 倍。非关键速度用 standard。
6. **Cursor router 代选；** Balance 推荐。管理员可软默认（新聊天走 router）或硬默认（锁 router）。
7. **计划一击并接地。** 点名文件、行号、错误类型；一轮一任务；用测试/成功标准定义完成；只贴需要的日志行。讲者例：含糊提示在 Fable 可比接地 Composer 贵约 175 倍。舵不动就新聊天重来。
8. **常驻上下文保持小。** 规则每轮都发，宜短；冗长流程用技能（相关才读）。修剪不用的 MCP 工具。
9. **侧聊与指针护窗。** 侧聊用父上下文提问但不打断、不填父窗；@ 聊天以指针到达，非整段拷贝。

## 验证

是否每任务新聊？规则是否短？Fast/高 effort 是否仅必要时？

## 注意

- 模型名与价格随时间变——以当时 evals 为准；课内倍数是讲者例子。

## 来源

- 课程：Model Selection and Token Efficiency
- 课节：Watch the recording
- 官方链接：https://learn.grok.com/learn/course/model-selection-token-efficiency/watch-the-recorded-webinar/watch-the-recording
