---
name: 在熟悉代码库打开本地代理
description: 需要在 Desktop Agents Window 用本地代理打开熟悉仓库，并让代理启动应用以便观察真实作业时使用。
---

## 何时使用

在熟悉代码库用简单请求起步（如启动应用），观察代理如何在你自己的代码里干活。

## 步骤

1. **选入口。** 练习用 Desktop + Agents Window（聊天与跟进）。也有 CLI 与 SDK。多数开发者从桌面开始——练习所需功能都在。点 Download Grok Build Desktop。
2. **用本地代理打开仓库。** 打开仓库即给上下文（代码、文件、文档）。本地代理跑在你电脑上，可访问文件与本地网络，便于紧密协作。打开 Agents Window → 本地代理打开仓库 → New Chat。改的是你每天跑的那份，合不合拍一眼可知。
3. **让它启动应用。** 代理查明如何运行、装依赖、起服务器，并在内置浏览器打开（旁侧或独立窗）。例：「Start the application.」聊天里跟推理与计划调整；缺东西就像指新同事看 setup 笔记。可能读 README、装依赖、起 dev server；需批准的命令会先停——读命令，符合预期再批。

## 试做与验证

- 安装 Desktop，Agents Window，本地代理打开首任务仓库，New Chat。
- 发 Start the application；浏览器点进你熟的一屏，确认行为与自己启动一致；未启动则读最近几条消息补缺失细节。

## 注意

- 先熟悉库 + 本地代理，再谈陌生库或云代理。
- 批准命令前先读，不要盲点 Allow。

## 来源

- 课程：Getting Started With Grok Build
- 课节：Open a codebase you know in Grok Build
- 官方链接：https://learn.grok.com/learn/course/getting-started-with-grok-build/get-set-up/open-a-codebase-you-know-in-grok-build
