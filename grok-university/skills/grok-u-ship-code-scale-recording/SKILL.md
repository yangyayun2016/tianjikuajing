---
name: 规模化交付录播：Bot 与 Build
description: 观看或回顾 Ship Code at Scale 录播、要把分诊到修复的链路缩短并用 BDK 固化时使用。
---

## 何时使用

规模化交付：把两日缺陷中继压到约 90 分钟线程；探索→共享→法典化；Grok Bot 与 BDK 分工；窄专家链。

## 步骤

1. **压缩中继。** 分诊 Bot 验重与去重 → repro Team Bot 发浅/深色截图 → 设计师同线程抓边界 → 一次合并，而非票与跟进 PR 来回。
2. **信任曲线三阶段：** 个人 Grok Bot 在沙箱 VM 探索脏活 → 工作流证明后发 Team Bot → 高量确定性流用 Bot Development Kit (BDK) 法典化。
3. **白话技能锁教训。** 如 Grafana repro 曾对公共 playground 复现 → 一行技能要求总在预热 Cloud Agent Environment 本地构建。
4. **开放式 VM 探索用 Grok Bot；** 需 eval 精度用 BDK（置信分、`npm run eval`，如上线前 48/50 路由准确）。
5. **BDK 像「Bots 的 Rails」叠在 Cursor SDK：** 打包工具、技能、MCP/host、子代理、Slack/Teams、长驻人在环等待、密钥、会话 trace；在 Cursor Deployed agents 下。
6. **链窄专家而非单体：** 仓库路由 BDK Bot + 各仓专用 repro Bot，覆盖前端/后端/移动。

## 验证

是否先个人证明再 Team 再 BDK？高量路由是否有 eval 门槛？

## 注意

- 课内 90 分钟、48/50 是讲者结果，不是保证 SLA。

## 来源

- 课程：Ship Code at Scale with Grok Bot and Cursor
- 课节：Watch the recording
- 官方链接：https://learn.grok.com/learn/course/ship-code-at-scale-with-grok-bot-and-cursor/watch-the-recorded-webinar/watch-the-recording
