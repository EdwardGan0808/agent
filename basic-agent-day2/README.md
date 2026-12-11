# Day 2：模块化 Agent 循环 | basic-agent-day2

[中文](#zh-cn) · [English](#en)

<a id="zh-cn"></a>

## 中文

将模型交互循环从命令行入口中拆出，形成更便于阅读和扩展的入口—执行器—工具结构。

### 核心实现

- `src/main.py` 负责客户端配置和用户交互。
- `src/agent.py` 负责模型决策、工具执行及观察结果回传。
- `src/tools.py` 集中维护工具实现，降低入口代码与具体工具的耦合。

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

这是用于理解执行流程的本地原型，尚未提供生产级运行隔离或系统性任务质量基准。本次文档更新未重新执行外部 API 评测。

---

<a id="en"></a>

## English

Separates the agent loop from the command-line entry point.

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
