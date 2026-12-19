---
name: 从仓库分享团队技能
description: 需要把个人技能迁入项目、经 PR 共享，并为必须遵守的部分补项目规则时使用。
---
## 何时使用

同事也给代理同一套说明，想用你的技能。个人技能只属于你；最简单的分享是放进双方已用的仓库。单独工作也受益：技能随代码在任意机器可用，后来者即用。

## 步骤

1. **认清四种范围。** User：`~/.cursor/skills`（仅你）。Project：仓库 `.cursor/skills`（该库所有人）。Built-in：如 `/create-skill`、`/canvas`。Plugins：打包的技能、规则、MCP、命令（跨库/跨队安装）。个人习惯用 user；属单一仓库的标准用 project；跨多库共享整套工作流用 plugin。
2. **个人技能测过后迁入项目。** 「Move the add-tests skill into this project so my team can use it.」→ 落到 `.cursor/skills/add-tests/SKILL.md`，个人副本移除。打开确认；同时扫其他项目技能，避免重叠导致代理难选。
3. **像代码一样合并。** Commit → PR → 请同事审。审三点：描述是否用人会说的词点名任务；每步是否符合今日团队做法；是否与另一项目技能重复。合并后该库每个代理可用。若有人个人技能同事，合并后请其删除或改名，避免双版本。
4. **必须永远成立的部分加项目规则。** 技能管「怎么做」；如「测试文件以被测文件命名」这类必须成立的，加规则，即使有人未调技能也能拿到。可让代理根据已捕获标准写规则 → 你审措辞 → commit。规则文件顶部菜单设应用：Always Apply / Apply Intelligently / Apply to Specific Files / Apply Manually（@ 提及）。若组织开 privacy mode，聊天可能无法创建规则：让代理「Show me the rule so I can add it manually」，再 Customize → Rules → Add Rule 粘贴。此方式先作用于你自己的代理；共享规则问团队流程。

## 试做与验证

- 让代理把技能移入项目；打开确认并查重叠。
- Commit + PR（独自则次日自审）。
- 合并后 New Chat、不点名技能地请求任务，确认选用；否则跟进 PR 收锐描述。

## 注意

- 重叠技能比没有更糟——合并前先扫目录。
- Privacy mode 下可能要手贴规则。

## 来源

- 课程：Directing Agents
- 课节：Share a skill with your team from the repo
- 官方链接：https://learn.grok.com/learn/course/directing-agents/give-agents-your-standards/share-a-skill-with-your-team-from-the-repo
