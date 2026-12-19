---
name: 把重复指令做成技能
description: 需要用 /create-skill 把多步流程收成个人技能、写好描述并在新代理上验证自动选用时使用。
---
## 何时使用

每次新代理加测试都不懂你们怎么写，只好扫库找模式——占窗且结果仍可能不合标准。技能把模式前置，少搜、少返工。

## 步骤

1. **判断是否值得成技能。** 任一信号即可：第二次向代理解释同一多步流程；把步骤复制给同事；每周同一手工清单（加测试、写 release notes）。第二次解释是最清晰信号。排除：一次性迁移、一行规则、几天一变的流程。每个技能描述进上下文；列表聚焦才帮代理选对。
2. **用 `/create-skill` 先做个人技能。** 描述任务、指向仓库标准、声明个人范围与名称。例：`/create-skill for how to add tests for a file I changed. Follow the test patterns in this repo. This is a personal skill named add-tests.` 个人技能在 `~/.cursor/skills`，仅你的代理用。在 Customize → Skills 滤镜（User/Project scope）查看。若误存成项目技能，先让它移到个人再测。
3. **写能被选中的描述。** 点名任务与适用时机，并用人们会打的词（add tests / write tests for this）。清晰例：「Adds tests for a changed file, following this repo's test folders and naming. Use when adding or changing code that needs tests.」含糊例：「Test helper.」——代理无法匹配而跳过。
4. **像审 PR 一样审技能文件，再新代理实测。** 核对步骤是否符合现行标准、有无过时内容、描述是否写清何时用。新代理上**不点名技能**地请求任务，看是否靠描述选中；未选中则改描述。要确保跑起来就 `/add-tests`。跳步或多余步就改技能，再同请求对比前后。

## 试做与验证

- New Chat 发 `/create-skill`，点名最常重复指令、仓库标准、个人技能名。
- 打开 `~/.cursor/skills` 编辑到符合标准。
- New Chat 不点名技能地请求任务；确认按序执行每步。忽略则用请求用语重写描述。

## 注意

- 先个人后项目，避免未测技能污染团队。
- 描述驱动选用；模糊描述等于没技能。

## 来源

- 课程：Directing Agents
- 课节：Turn an instruction you repeat into a skill
- 官方链接：https://learn.grok.com/learn/course/directing-agents/give-agents-your-standards/turn-an-instruction-you-repeat-into-a-skill
