---
name: 给代理做好工作所需的输入
description: 需要按指令、工具、模型、上下文四输入写可验收请求，并描述结果而非猜实现时使用。
---

## 何时使用

含糊请求换来要修的猜测代码，修代理的猜可能比自己写更久。结果取决于少数输入，多数你可控。

## 步骤

1. **四输入。** Instructions：提示 + 适用规则（常驻指令）。Tools：改文件、跑命令、搜索、MCP 等。Model：认模式并写回复的程序。Context：你给的文件、代码、文档、错误。产品会帮选模型与收上下文；你每条提示写指令，打开库/点名文件/粘贴错误时加上下文。
2. **代理循环四步。** Understand → Plan → Act → Verify，直到完成。聊天里可见：开文件理解、列步骤、编辑、跑测；失败则回环。每步依赖你的请求。
3. **你描述结果，代理写代码，你评判。** 好请求答新同事四问：变什么？在代码哪变？跟哪些模式/限制？双方如何知完成？例：「Fix the $400 suggested credit on dsp_1043 in lib/disputes/suggested-credit-api.ts. Follow the patterns in this repo. Done when tests pass.」对比「Fix the login bug」——文件、做法、完成都靠猜。也写清范围外：「Don't implement validation。」避免多余工作等你审。

## 试做与验证

- 一句写清首任务应变什么；补文件/文件夹/屏幕；补模式或限制（含范围外）；以完成定义收尾并保存。
- 回读确认四问都答了。

## 注意

- 每多一处猜测就多一次可能要撤销的工作。

## 来源

- 课程：Getting Started With Grok Build
- 课节：Give the agent what it needs to do good work
- 官方链接：https://learn.grok.com/learn/course/getting-started-with-grok-build/work-with-an-agent/give-the-agent-what-it-needs-to-do-good-work
