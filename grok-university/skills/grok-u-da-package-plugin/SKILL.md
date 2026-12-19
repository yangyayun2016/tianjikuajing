---
name: 把团队工具流打成插件
description: 需要把 MCP、规则、技能、自定义代理与命令打成可安装插件，让全队同一方式用外部工具时使用。
---
## 何时使用

连上服务器只给「能用工具」，不告诉「团队希望怎么用」。例如每个修 bug 结尾应用模板评论写根因、修复与证明测试——没有共享标准，每人代理写法不同，事后还要整理跟踪器。插件把服务器与标准绑在一起。

## 步骤

1. **决定插件装什么。** 可含：公司工具链 MCP、必须发生的规则、怎么做的技能、专用自定义代理、命令。一例安装拿到整套工作流。修 bug 插件可捆：议题跟踪 MCP +「每次修复含测试」规则 + 走完修复并评论的技能。无插件则每人分别连服务器、拷规则、装技能。
2. **先查 Marketplace。** 公共 Marketplace：经审官方插件。团队 marketplace：组织私有插件。管理员可设 Optional / On by default / Required。装前查是否已有同事做的工作流，并检查捆绑 MCP/规则/技能是否重复。
3. **安装。** Customize → Plugins → Browse Marketplace → Install（可用 scope 滤）。本地试用：拷到 `~/.cursor/plugins/local` 后重载（Teams/Enterprise 需允许本地导入）。Customize → Plugins 审内容含哪些 MCP。不用就 Uninstall，只留需要的服务器。
4. **用白话跑工作流。** 例：「Work on a standard bug fix for the issue where <短描述>.」代理经 MCP 找议题、修复、按团队模板更新。打开跟踪器核对评论；未自动选中技能则 `/standard-bug-fix`。模板可活在插件内技能，使评论结构一致（根因 / 修复 / 测试）。

## 试做与验证

- 查市场是否有覆盖 backlog 跟踪器更新的插件，或问同事。
- 安装或本地加载后审技能、规则、MCP。
- 让代理对 backlog 议题跑插件工作流，确认跟踪器结果符合标准且无需额外说明；尚无插件则列出它应含的技能、规则、MCP。

## 注意

- 装前查重复规则/技能。
- 不用的插件应卸，避免多余 MCP 占窗。

## 来源

- 课程：Directing Agents
- 课节：Package your team's tool workflow as a plugin
- 官方链接：https://learn.grok.com/learn/course/directing-agents/connect-agents-to-your-tools/package-your-teams-tool-workflow-as-a-plugin
