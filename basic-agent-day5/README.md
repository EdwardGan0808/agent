# Day 5：可观察的工具型 Agent | basic-agent-day5

[中文](#zh-cn) · [English](#en)

<a id="zh-cn"></a>

## 中文

在规划与执行流程上加入网页搜索、本地文件读写、交互界面和运行记录，形成从用户请求到工具执行、结果展示和日志分析的完整本地演示。

### 核心实现

- Tavily 搜索、计算器、时间查询与文件读写构成工具集合。
- Streamlit 界面通过 runner 调用执行流程，将界面与任务逻辑分离。
- 记录运行成功状态、延迟、执行步数及工具活动，并提供日志汇总脚本。

### 本地运行

以下命令在当前子项目目录执行，各子项目使用独立虚拟环境：

```bash
python -m venv .venv
# 激活虚拟环境后：
python -m pip install -r requirements.txt
```

将 `.env.example` 复制为 `.env`，在编辑器中填写 `DEEPSEEK_API_KEY` 与可用的 `DEEPSEEK_MODEL`。本模块还需要 `TAVILY_API_KEY`。真实密钥不要写入代码或提交到 Git。

```bash
python src/main.py
```

图形界面与日志汇总：

```bash
python -m streamlit run src/app.py
python eval/evaluate.py
```

汇总脚本读取已有 `logs/agent_runs.jsonl`，不自动执行任务集；应先运行任务生成日志。

### 适用范围

文件工具没有安全沙盒，界面没有应用级认证，仅适合可信输入的本地演示。日志中的成功状态不等同于答案正确性。本次文档更新未重新执行外部 API 评测。

---

<a id="en"></a>

## English

Adds web search, local file tools, a Streamlit interface and run-log evaluation.

Run commands from this subproject directory, using its own virtual environment:

```bash
python -m venv .venv
# Activate the environment for your shell.
python -m pip install -r requirements.txt
```

Copy `.env.example` to `.env` and fill the empty key fields locally. Never commit `.env`. The model name is configurable; use one available to your account.

For the UI, run `python -m streamlit run src/app.py`. After collecting runs, execute `python eval/evaluate.py` from this directory. This script summarizes logged runs; it does not automatically execute `eval/tasks.json`.

File tools access local paths without a security sandbox. Run locally with trusted input; do not expose this demo directly to the public internet.

```bash
python src/main.py
```

This is a learning prototype. Model quality and external API behavior were not re-benchmarked during repository cleanup.
