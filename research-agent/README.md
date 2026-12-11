# 基于证据的迭代研究 Agent | research-agent

[中文](#zh-cn) · [English](#en)

<a id="zh-cn"></a>

## 中文

将复杂研究请求拆为子问题，检索网络证据、评估证据充分性，并围绕尚未解决的问题继续迭代。实现重点是组织研究过程与证据记录。

### 核心实现

- planner 将研究目标拆解为子问题，researcher 通过 Tavily 检索。
- evaluator 与 sufficiency 模块评估已有材料及其充分性。
- research_loop 组织后续研究，evidence_store 保存证据记录。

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

### 适用范围

证据充分性判断包含模型评估，不能代替人工核实；搜索结果的相关性不等于事实可靠性。本次文档更新未重新执行外部 API 评测。

---

<a id="en"></a>

## English

Plans research questions, retrieves web evidence, assesses sufficiency and iterates.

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
