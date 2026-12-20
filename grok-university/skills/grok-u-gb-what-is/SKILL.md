---
name: 认识 Grok Build 代理循环
description: 第一次接触 Grok Build、需要理解代理如何读库计划编辑并自检，以及 Desktop/CLI/SDK 入口时使用。
---

## 何时使用

要把编码任务用白话交给代理：它读代码库、规划、改文件、跑命令并自检，你在保留前审阅改动。课内若见 Cursor，即指 Grok Build；`.cursor/` 仍适用。

## 步骤

1. **建立画面。** 钱相关测试过夜失败、同事要改设置页、两个 PR 待审、下冲刺导出大文件方案未定——单是失败测试与设置改动就可能耗尽上午。把钱测试连同「通过长什么样」交给代理，你去比较导出方案；设置改动同样交出；结束后读改动、保留，再审 PR。
2. **三条入口。** Desktop：在 Agents Window 开代理、聊天、跟进。CLI：终端跑代理，可脚本化。SDK：把同一代理嵌进自有应用。起步用桌面 + 本地代理：改的是你电脑上每天跑的那份代码，你能立刻判断是否合拍。
3. **跟一条任务四步。** 告知失败测试与通过标准 → 代理读测试与覆盖代码并计划 → 边改边跑测自检 → Changes 看增删行。例：「The money tests are failing. Find the cause and fix it.」保留前像审同事 PR：警惕未预期文件、是否改了 `money.ts` 而非改测试糊弄通过；接近就用跟进提示纠正。
4. **两习惯。** 开始前写下可检查的「完成」定义（两测试文件通过）；结束后审再保留。模糊请求、团队忌讳的路径、未完成就停——靠这两习惯抓。
5. **按需选模式。** 直接编辑用默认（不选 mode）。另有 Plan、Debug、Multitask、Ask。组织可能限制模型等能力。

## 试做与验证

- 打开 Desktop → Agents Window → 熟悉库本地代理 → New Chat。
- 提示：「Explain what this codebase does and list its main folders. Don't edit any files or run any commands.」对照所知；Changes 无改动；Files 文件夹与列表一致；列了不存在的文件夹则追问读了哪些文件。

## 注意

- 代理会误读含糊请求或选团队避开的做法——定义完成 + 审 Changes 不可省。

## 来源

- 课程：Getting Started With Grok Build
- 课节：What is Grok Build
- 官方链接：https://learn.grok.com/learn/course/getting-started-with-grok-build/get-oriented/what-is-grok-build
