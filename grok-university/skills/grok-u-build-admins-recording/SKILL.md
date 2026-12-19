---
name: Grok Build 管理员录播：团队治理
description: 观看或回顾 Grok Build for Admins 录播、要配置企业隐私、模型、花费与护栏时使用。
---
## 何时使用

Grok Build 管理员治理：隐私与 SSO/SCIM、团队默认 vs 组放宽、模型变体成本、花费硬/软限、护栏层、云代理与可观测性。内容来自公开档案与 Session notes。

## 步骤

1. **基线：** 企业默认 privacy mode（零保留）；接 SSO（可强制）；开 SCIM；经 MDM 设允许的团队 ID，避免公司设备登个人账户。
2. **团队默认是地板，组只加。** 团队与组冲突时取更宽松（更高花费上限、模型并集、最松设置）→ 故团队默认宜严，用组给特定人群扩权。SCIM 组也可驱动团队成员。
3. **模型成本控在变体级。** 除开关提供商/模型外，可关 thinking、fast、扩上下文、高努力变体。同模型努力级别成本可差约三倍。
4. **花费限硬或软。** 硬限切断；软限告警；百分比告警月中早提醒。可将 Cursor router 作新代理默认，引导更省选择。
5. **护栏分层：** Run mode 定何需批；推荐 Auto-review；沙箱定能跑什么且默认阻网；MCP 控外工具；Hooks 是确定性最后一道，可 fail closed。
6. **云代理另有管控：** 仓库访问、会话保留、网络出口、私网；可自托管但开销大。
7. **Grok Bot 复用同一治理：** 共享插件与 MCP 策略、出口、成员关不掉的团队规则、强制 Auto-review。
8. **可观测：** 审计日志、hooks 提示级日志、OTel、Admin API、分析。
9. **自动化可用服务账户跑，** 免耗光个人预算。

## 验证

团队默认是否严于组？危险变体是否关？Hooks 失败是否 closed？

## 注意

- 「最宽松获胜」意味着松组会抬高整队风险面——组放权要审。

## 来源

- 课程：Grok Build for Admins
- 课节：Watch the recording
- 官方链接：https://learn.grok.com/learn/course/grok-build-for-admins/watch-the-recorded-webinar/watch-the-recording
