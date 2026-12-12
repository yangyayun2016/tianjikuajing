---
name: 五步启动 Grok Bot 日常工作
description: 要从零用五步搭起主 Bot、晨间简报、文风与规则、例程收客诉、并加第二个研究 Bot 时使用。
---

## 何时使用

希望醒来就有会议简报与待回草稿、客诉进一张表并带调研回复、再有第二个 Bot 做客户研究。聊天只回答就停；Bot 要在真实工具里把活做完，合上笔记本仍继续。

## 步骤

### 五步

### 1. 创建主 Bot 并给首个任务

主 Bot 是主联系人：会主动找你，并协调其他 Bot。

1. 打开 Grok Bot → Create primary Bot → 起名 → 选形象形状与颜色 → Create。
2. 首条消息定岗位与边界，例如：「You help me run my week. Ask before you send or post anything. Remember this.」再给真实任务，如「Outline my weekly team update。」清晰终点告诉 Bot 何时算做完；从草稿而不是空白页起步。
3. 点聊天顶部 Bot 名打开详情 → 点头像 → Generate（如「a paper airplane over a city」）或 Upload → Set avatar。
4. 在聊天输入「Set my accent to Bot color」，或在 Settings > Appearance > Accent，让消息带 Bot 色，侧栏更好认。

### 2. 连接应用并要晨间简报

1. 在聊天说「Connect my email, calendar, Slack, Drive, and Google Sheets」，或在侧栏 Connect apps；在每张 Connect 卡上登录并批准。连接用你自己的账户；Bot 只能做该账户能做的事。应用连接比网站点击更可靠。
2. **切勿把密码或 API 密钥贴进聊天。**
3. 要晨间简报：「Brief me on today's meetings. Draft replies to emails that need me.」可再改，如「Add who's in each meeting。」每份草稿等你审再发。

### 3. 教文风与规则

两类知识：Memory 存事实与偏好（属单个 Bot）；Skill 存可重复做法（你所有 Bot 共享）。

1. 记偏好：「I like updates as short bullets. Remember this.」再用「What do you remember about me?」核对；要改就说「Use bullets only in briefs。」
2. 存文风技能：「Read my last 20 sent emails and my Slack messages in [channel]. Describe how I write. Then save it as a skill called my writing style.」再补指针如「Add to the skill: short paragraphs in team updates.」并说「Always use this skill for emails and Slack messages.」用「Draft my weekly team update」试。
3. **演示优于口述：** 点消息框左侧 + → Teach a task → 在 Bot 电脑上做一遍（如无连接应用的客户门户查单）→ 结束后让它把录像收成 Skill。

### 4. 设例程：晨间简报 + 客诉进表

例程也在 Bot 详情的 Details 页查看与编辑。

**晨间例程：** 让 Bot 每个工作日早上出简报并起草回复；确认它回你的触发描述。

**客诉进一张表：**

1. 「Create a Google Sheet named Customer requests. Add the columns Date, From, Request, Source, and Label.」
2. **邮件例程：** 「When a customer email arrives, add the request to [Customer requests sheet]. Label it External if the sender is outside [your domain], or Internal if not. Research the customer and draft a reply in my writing style. Save it as a draft.」核对触发。
3. **Slack 例程：** 先在 Slack 把 Cursor / Grok Bot 应用邀进频道；再「Watch [channel name] for ticket emoji reactions. Add each marked message to [Customer requests sheet]. Label it Internal if a teammate posted it, or External if not. Research the customer and draft a reply in my writing style. Save it for my review.」
4. 邮件与 Slack 各需独立例程；只抓新请求。触发保持窄（单频道或发件人），避免忙流每次吵醒 Bot。草稿等你审，不外发。

### 5. 经主 Bot 加第二个研究 Bot

所有 Bot 共享一台云电脑，一处登录别处可用。新 Bot 一律经主 Bot 创建。

1. 「Create a Bot called Customer research. It researches each customer before my calls and sends me a brief.」审批准卡片。
2. 「Ask Customer research to brief me on [customer name] before my next call.」主 Bot 交接，研究 Bot 在自己聊天出简报。

## 完成后应具备的能力

工作日晨间简报与草稿回复；记住如「更新用短要点」的偏好；按你的声音写草稿；重复你演示过一次的任务；公开发帖前先问；把邮件与 Slack 客诉记入表并标 External / Internal；调研客户并起草回复待审；把研究交给第二个 Bot 并带回简报。

## 验证（Try it）

- 已创建主 Bot 并设头像
- 已让它大纲周更
- 已连接邮件与日历并要过晨间简报
- 已保存 my writing style 技能
- 已为邮件与 Slack 设客诉例程

## 注意

- 密码与 API 密钥永不进聊天。
- 例程触发要窄；草稿默认待审。
- 新 Bot 经主 Bot 创建，避免名册散乱。

## 来源

- 课程：Getting Started With Grok Bot in 5 Steps
- 课节：Main
- 官方链接：https://learn.grok.com/learn/course/getting-started-with-grok-bot-in-5-steps
