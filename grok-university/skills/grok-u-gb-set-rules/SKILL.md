---
name: 写规则让代理遵守标准
description: 需要把反复提醒收成可测规则、选 user/project/team 范围，并用 /create-rule 或手贴创建时使用。
---

## 何时使用

几轮后发现总在写同一提醒：别改名、用我们的日期格式、动那屏先问。忘一次就换来要撤销的改动。规则存一次，每请求都遵守。

## 步骤

1. **强规则三特质。** 点名具体行为（如编辑 migration）；说明应改做什么或不适用何时；可用单请求测结果。例：「Never edit files in the migrations folder. To change the database schema, add a new migration file instead.」无 migrations 则换团队真正守的行为（如勿把 API 密钥写入源码）。
2. **选最窄够用的范围。** User：跟你跨库、不影响他人，适合偏好与试规则。Project/Team：全员应守的标准。也可用根目录 `AGENTS.md` 作该库常驻说明（例：日期只用 `utils/date`，勿加新日期库）。
3. **用 `/create-rule`。** 描述行为、替代做法、范围。Customize → Rules 滤镜（User scope）查看。
4. **用禁止项实测。** 故意要求改现有 migration 列；应拒绝并建议新 migration。仍改则请代理建议更清晰措辞，更新再测。
5. **Privacy mode 下手贴。** 「Show me the rule so I can add it manually.」→ Customize → Rules → Add Rule → 粘贴保存。
6. **先认组织已有设置。** 未添加的规则/MCP 可能来自团队或 `.cursor/mcp.json` / 团队 marketplace 插件。先读再写，避免重复或矛盾。

## 试做与验证

- 把练习中重复提醒改写成「行为 + 改做什么」；`/create-rule` 为 user 规则；Customize 确认出现。
- 请求规则禁止之事，确认遵守；否则改措辞再测。

## 注意

- 未测规则可能无效。
- 团队已有规则时先对齐再新增。

## 来源

- 课程：Getting Started With Grok Build
- 课节：Set rules so the agent follows your standards
- 官方链接：https://learn.grok.com/learn/course/getting-started-with-grok-build/customize-how-you-work/set-rules-so-the-agent-follows-your-standards
