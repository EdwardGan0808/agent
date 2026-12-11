# Day 3：多轮会话与显式状态 | basic-agent-day3

[中文](#zh-cn) · [English](#en)

<a id="zh-cn"></a>

## 中文

在工具调用循环中维护会话历史和执行状态，使后续请求能够利用当前进程内的已有对话，并让工具使用过程可检查。

### 核心实现

- 用 `state["messages"]` 保存当前会话的用户、模型和工具消息。
- 累计执行步数、工具调用次数，记录最近一次使用的工具。
- 将工具执行异常作为观察结果反馈；单轮 Agent 循环设有步数上限。

### 本地运行

以下命令在当前子项目目录执行，各子项目使用独立虚拟环境：

```bash
python -m venv .venv
# 激活虚拟环境后：
python -m pip install -r requirements.txt
```

将 `.env.example` 复制为 `.env`，在编辑器中填写 `DEEPSEEK_API_KEY` 与可用的 `DEEPSEEK_MODEL`。真实密钥不要写入代码或提交到 Git。

```bash
python src/main.py
```

### 适用范围

会话状态仅在当前进程内维护，不等同于持久化记忆或长期记忆系统。本次文档更新未重新执行外部 API 评测。

---

<a id="en"></a>

## English

A stateful tool-using agent that retains in-process conversation history and tracks execution steps, tool calls and the last tool. This is session state, not persistent long-term memory.

Run commands from this subproject directory, using its own virtual environment:

```bash
python -m venv .venv
# Activate the environment for your shell.
python -m pip install -r requirements.txt
```

Copy `.env.example` to `.env` and fill the empty key fields locally. Never commit `.env`. The model name is configurable; use one available to your account.

```bash
python src/main.py
```

This is a learning prototype. Model quality and external API behavior were not re-benchmarked during repository cleanup.
