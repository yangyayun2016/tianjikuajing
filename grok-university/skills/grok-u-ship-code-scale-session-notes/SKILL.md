---
name: 规模化交付讲座要点
description: 需要按 Ship Code at Scale 笔记对照探索、分享、BDK 固化路径时使用。
---

## 何时使用

要把缺陷中继压短，并按探索→共享→法典化选择 Grok Bot 或 BDK。

## 步骤

1. **把两日中继压进同线程。** 分诊 Bot 验证并去重报告；repro Team Bot 发浅色/深色截图；设计师在同一 Slack 线程抓住边界；修复一次合并，而不是票与跟进 PR 来回。
2. **沿信任曲线三阶段攀爬。** 先用个人 Grok Bot 在沙箱 VM 探索脏活；工作流证明后发成 Team Bot；高量且确定的流程用 Bot Development Kit (BDK) 法典化。
3. **用白话技能锁住教训。** 例如 Grafana repro 曾对公共 playground 复现时，一行技能要求总在预热的 Cloud Agent Environment 里本地构建。
4. **开放式 VM 探索用 Grok Bot；需要 eval 精度用 BDK。** 棘手 VPN 复现适合灵活 Linux VM；每天跨 8+ 微服务路由成百告警适合带置信分与 `npm run eval` 的代码定义 BDK Bot（课内例：上线前 48/50 路由准确）。
5. **把 BDK 当作叠在 Cursor SDK 上的「Bots 的 Rails」。** 打包工具、技能、MCP 与 host 连接、子代理、Slack/Teams 频道、长驻人在环等待、密钥与会话 trace，落在 Cursor 的 Deployed agents 下。
6. **链窄专家，而不是一个单体。** 仓库路由 BDK Bot 搭配各仓专用 repro Bot，覆盖前端、后端与移动仓库。

## 验证

高量确定性流是否已有 eval 门槛？是否先个人证明再 Team 再 BDK？

## 注意

- 课内 90 分钟与 48/50 是讲者结果，不是保证 SLA。

## 来源

- 课程：Ship Code at Scale with Grok Bot and Cursor
- 课节：Session notes
- 官方链接：https://learn.grok.com/learn/course/ship-code-at-scale-with-grok-bot-and-cursor/watch-the-recorded-webinar/session-notes
