---
name: 按任务匹配 Ask Plan Debug Multitask
description: 需要在未约定做法前避免乱改文件，按 Ask/Plan/Debug/Multitask/默认构建选型时使用。
---

## 何时使用

并非每个请求都要新代码：要先懂陌生代码、先审计划、或先诊断失败。未约定做法就开改，只会审并撤销不想要的改动。

## 步骤

1. **模式与循环的关系。** Ask：改前答关于陌生代码的问题。Plan：列出步骤与将碰文件，你纠正后再改。Debug：提出根因假说并加日志取证。Multitask：多部分并行。不选 mode = 默认：写代码、改文件、跑命令直到满足完成定义。提示框菜单或 Shift+Tab 切换；清掉所选即回默认。模型在另一控件选；新代理默认 Auto（Teams/Enterprise 上 Auto Balance + Optimize For；Individual/Pro 显示 Auto 与 Fast/Context/Effort/Model）。CLI 用 `/ask` `/plan` `/debug`。
2. **Ask。** 面向刚加入的库或他队代码。例：「Tell me what this application does in 2 sentences.」先定向再改，避免建立在错误理解上的请求。
3. **Plan。** 跨多文件或做法未定时。请求写法同常：结果、位置、范围外。例：客户详情改邮箱、不做校验 → 计划落在发票详情 Customer 卡、列文件与验证 URL。像读设计笔记审计划；可跟进改或直接编辑计划。对了就清 Plan 回默认构建（模式菜单无单独 Build；计划卡若有构建动作可点）。
4. **默认构建。** 范围清、能说清变什么与怎么验，可直接无 mode。计划最有用在：跨多文件、做法不清、错路会换来漫长审阅时。
5. **Debug。** 失败且不知为何。描述失败（如失败测试名）；代理列假说、加日志；你选假说并复现；同意根因后针对性修，再复现，去掉日志。

## 试做与验证

- Ask 两句应用说明；Plan 一小改并写范围外；计划对后清 Plan 构建；测失败则 Debug 选假说再修。
- 记下首任务该从哪一 mode 起。

## 注意

- 未约定就默认乱改是常见浪费。
- Plan 纠正成本远低于错实现后再拧。

## 来源

- 课程：Getting Started With Grok Build
- 课节：Match the mode to the task
- 官方链接：https://learn.grok.com/learn/course/getting-started-with-grok-build/work-with-an-agent/match-the-mode-to-the-task
