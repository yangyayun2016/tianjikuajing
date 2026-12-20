---
name: 只连接工作流需要的 MCP
description: 需要把议题跟踪等外系接到代理、控制 MCP 面与 Allowlist，并在连不上时用本地笔记兜底时使用。
---
## 何时使用

大量上下文在库外：缺陷在议题跟踪、决策在文档、数字在看板。够不着就只能手贴进提示再手贴回。MCP 让代理自己读议题、评论、查页。

## 步骤

1. **弄清 MCP 服务器加了什么。** 服务器把代理接到外部工具，暴露称为 tools 的动作。例：议题跟踪有读（列票）与写（改状态、评论）。Enterprise 上管理员审批连到公司工具的服务器，且可按**单个工具**批——可读查询、写更新需批。
2. **只连最少需要的服务器。** 原因三：更小安全面；首提示前就加载的工具定义更少、窗口更省；相似动作的两服务器不易选错工具。从一开始精选；在 Context Usage 看 MCP 启动 token；Customize → MCPs 把暂不用的关掉；只要读时关掉写/管理工具。
3. **先查组织允许什么。** Settings > Agents > Execution and Approvals → Run Mode 选 Auto-Review (with Sandbox) → Allowlist Options（Command、MCP、Fetch Domain、Read）。MCP Allowlist 列出不问就跑的工具；其余由 Grok Build 先审，风险高则另寻路径或请你批。团队 allowlist 会替换个人的——你允许过的工具可能又开始询问。
4. **启用后观察工具调用。** Customize → MCPs → 打开议题跟踪服务器开关（可逐工具开关）→ 登录 → New Chat：「List the open issues…」展开每次工具调用，看请求与返回；结果不对时区分「问错」还是「跟踪器回错」。
5. **连不上时按序查。** (1) Customize → MCPs 是否仍登录（过期 token 最常见）。(2) 网络/VPN——内网跟踪器常需公司网。(3) 组织审批——Teams/Enterprise 未批则找管理员。仍不行：把议题细节拷进本地 `issue-notes.md` 用 @ 提及，先修测，重连后再回帖摘要。

## 试做与验证

- 查 MCP Allowlist。
- 打开议题跟踪 MCP，审逐工具开关。
- New Chat：「Read the issue for <backlog> from our issue tracker.」确认工具调用读到真议题；若不允许跟踪器，用已批准的文档类服务器练。

## 注意

- 更多服务器 ≠ 更好代理。
- 手贴密码/密钥进聊天不是 MCP 替代方案。

## 来源

- 课程：Directing Agents
- 课节：Connect only the MCP servers your workflow needs
- 官方链接：https://learn.grok.com/learn/course/directing-agents/connect-agents-to-your-tools/connect-only-the-mcp-servers-your-workflow-needs
