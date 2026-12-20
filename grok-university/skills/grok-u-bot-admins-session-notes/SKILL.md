---
name: Grok Bot 管理员讲座要点
description: 需要按 Grok Bot for Admins 笔记快速核对工具控制、钩子、审计与试点推送时使用。
---
## 何时使用

管理员要把讲座要点变成上线清单：执行隔离、工具与出口、规则与 Auto-review、VM 引导、审计、试点与用量。

## 步骤

1. **认清架构。** Desktop 与移动端是薄客户端；Bot 在每用户隔离的 Linux VM 里云端执行；agent harness 调模型，并强调零日数据保留。
2. **前置管控工具、本机与出口。** 复用 Grok Build 的 MCP 目录；关掉破坏性 MCP 工具（例如 Google Drive 的 delete）；必要时关闭本机文件执行；对浏览器/终端流量与 MCP 调用统一网络 allowlist。
3. **分层护栏。** Team Rules 把常驻政策注入每个 Bot 的系统提示；Auto-review 在敏感步前评估回复、MCP 调用与电脑动作；Inference Hooks（早期访问）可让 Palo Alto / Zscaler 一类网关在模型推理前允许或拒绝提示。
4. **用团队 setup 脚本引导 VM。** 启动时装公司 VPN 或 EDR（如 CrowdStrike）；管理员密钥对 Bot 隐藏；可用保留策略与 Admin API 批量重启、擦除或闲置后自动删除 VM。
5. **审计人与 Bot。** 审计日志覆盖管理与用户事件；OpenTelemetry 自动导出完整 Bot 提示、回复与 MCP 工具调用到你的采集端。
6. **先试点再推默认 Team Bot。** Enterprise 可保持关闭直到启用；用试点或 SCIM 组起步（Grok Build 席位已有访问）；与职能负责人共建共享 Team Bot，并按部门设为默认。
7. **分清 Team Bot 记忆。** Slack 频道里更新共享记忆；私信或 Grok Bot 应用内保持 per-user 记忆，并默认使用调用者自己的工具权限，除非显式绑定服务账户。
8. **同时看自动化层级与花费。** 用量分析按部门与自动化档分类（未自动化问答、人批半自动、全自动例程），并配团队/组/用户花费上限。

## 验证

破坏性工具是否关闭？网络 allowlist 是否覆盖 MCP？试点是否先于全员默认 Bot？

## 注意

- 绑定服务账户须显式；默认跟调用者权限。

## 来源

- 课程：Grok Bot for Admins
- 课节：Session notes
- 官方链接：https://learn.grok.com/learn/course/grok-bot-for-admins/watch-the-recorded-webinar/session-notes
