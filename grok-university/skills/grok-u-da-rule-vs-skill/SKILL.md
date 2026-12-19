---
name: 区分规则与技能
description: 需要把反复指令分成「必须/禁止」的规则与「怎么做」的多步技能，并避免用错形态时使用。
---
## 何时使用

你标出最常重复的那条指令后：每个新代理都没有它，你再解释一遍，忘细节还会漂。新同事也需要同一说明——写一次，让每个代理与队友同源。

## 步骤

1. **规则说必须发生什么。** 适合跨多任务的约束：必用错误格式、命名约定、禁止提交密钥。三级：user rules（个人设置，跟你进每个库）、project rules（`.cursor/rules`，仓库人人有）、team rules（团队）。冲突时：**team > project > user**。`AGENTS.md` 在仓库根，作该库常驻说明，可在需要多条 project rules 前先从它起步。例：用户规则要英式评论、团队要美式——团队赢。规则还有四种应用模式（Always / Intelligently / Specific Files / Manually，见分享技能课）。
2. **技能说怎么做某事。** 适合多步流程：如何加测试、写库查询、起草 release note。每技能一文件夹，`SKILL.md` 含 name、description 与步骤；可像代码一样读改审。代理不每任务加载全部技能：读 description，请求匹配才用；也可用 `/技能名` 直调。描述含糊会导致好技能闲置——清晰描述应点名任务与适用时机。
3. **对照选型，避免错形态。** 规则：短 must/must-never。技能：描述 + 步骤列表。错用后果：Always Apply 规则里塞 40 行流程会撑爆每段聊天；把安全禁令只放在技能里，技能不跑就失效。许多标准需要两者：规则强制测试文件命名；配对技能走完找测试目录、写用例、跑套件。

## 试做与验证

- 打开你给出最常重复指令的最近聊天。
- 列出所有「必须/绝不」——每条成规则。
- 列出完成任务的步骤——合成技能。
- 检查：规则通常一句，以 always/never/use 起；技能通常要步骤列表。把一行「技能」挪到规则；步骤列表留给下一课做成技能。

## 注意

- 长流程不要塞 Always Apply 规则。
- 安全禁令不要只活在偶尔才加载的技能里。

## 来源

- 课程：Directing Agents
- 课节：Choose between a rule and a skill
- 官方链接：https://learn.grok.com/learn/course/directing-agents/give-agents-your-standards/choose-between-a-rule-and-a-skill
