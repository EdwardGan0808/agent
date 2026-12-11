# Day 4：任务规划与逐步执行 | basic-agent-day4

[中文](#zh-cn) · [English](#en)

<a id="zh-cn"></a>

## 中文

采用 Planner / Executor 分层：先将请求拆成步骤，再逐项执行计划，并把当前步骤和已完成结果提供给执行器。

### 核心实现

- `src/planner.py` 生成任务计划，`src/agent.py` 执行计划。
- 状态中维护计划、当前步骤与已完成步骤。
- 每个计划步骤具有执行预算；保留工具调用与反馈过程。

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

模型生成的计划和步骤完成判断仍需检验；分层结构不保证任务执行正确。本次文档更新未重新执行外部 API 评测。

---

<a id="en"></a>

## English

Adds explicit planning and plan execution.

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
