---
name: 用 @ 把上下文精确交给代理
description: 需要用 @ 提及文件、终端、聊天、Canvas、分支或浏览器，避免宽搜撑爆窗口时使用。
---
## 何时使用

你已知道答案在哪，宽问题却仍让代理全库搜——既慢又占窗。用 @ 把任务需要的文件、终端、旧聊天等直接递过去。

## 步骤

1. **掌握六类提及。**  
   - 文件/文件夹：`@path`（如 `@components/invoice-table.tsx`、`@lib/disputes/`）  
   - 终端：`@Terminals` 附上最近命令输出与栈  
   - 聊天：`@聊天名` 或菜单里的 Chats（如 `@Agent1`）  
   - Canvas：`@Canvas` 或具名画布  
   - 分支：`@Branch` 附上相对 main 的全部改动  
   - 浏览器：`@Browser` 附页面、URL、控制台  
   提及告诉代理往哪看，可跳过搜索。输入 `@` 与路径开头，从列表点选。
2. **同提示可组合多种源。** 例（Ask）：`@Terminals @Branch This test failed on my branch. Did my branch change cause it, and is anything in the diff risky?`——课内结果说明失败因客户端仍拼 v1 路径，而分支只加了 JSDoc，行为风险低。
3. **加有用的，不是加你有的全部。** 任务需要的文件好过「可能相关」的整包。从小开始；代理要更多、或答案露缺口时再加。缺口常表现为猜测（描述函数「大概」做什么）。先给确定需要的那一个文件；若回复猜到另一文件的 helper，下一消息再 @ 它。已知 bug 在某文件夹时，@ 该文件夹 + 失败终端，从证据起步。
4. **用 Chats 复用另一代理的成果。** Agent1 若已用大量窗口画完领域图，新代理只需判断改一个组件是否波及全局：New Chat → Ask → `Using the domain map in @Agent1, does refactoring @invoice-table.tsx change anything across the rest of the application?` 新代理沿用地图、窗口聚焦组件；大库上差距更明显。

## 试做与验证

- 新开并改名 Agent2；Ask 同一领域问题但 @ 一个 backlog 相关文件；对比 Agent1 的 token——通常更少；若更多，看 breakdown（文件可能导入大半库）。
- 跟进时 @Agent1 地图，确认 Agent2 从地图答而非再扫库。

## 注意

- 宽搜会先填窗再干活；能 @ 就不要让它 rediscover。
- 猜答案是缺文件信号，不是「模型笨」。

## 来源

- 课程：Directing Agents
- 课节：Point each agent at the context it needs
- 官方链接：https://learn.grok.com/learn/course/directing-agents/give-each-agent-the-right-context/point-each-agent-at-the-context-it-needs
