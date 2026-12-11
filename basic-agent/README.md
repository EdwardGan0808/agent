# 基础工具调用 Agent | basic-agent

[中文](#zh-cn) · [English](#en)

<a id="zh-cn"></a>

## 中文

使用模型的工具调用接口，将用户请求转换为可执行的算术或时间查询，再将工具结果返回模型生成回答。这个最小版本展示了 Agent 如何连接自然语言决策与确定性函数。

### 核心实现

- 在 `src/main.py` 中组织消息、工具定义和模型交互。
- 在 `src/tools.py` 中实现计算器与当前时间查询。
- 保留工具反馈，使模型能够基于执行结果继续回答。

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

A minimal model/tool loop with calculator and time tools.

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
