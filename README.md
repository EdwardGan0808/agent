# Agent 工程实践 | Agent Engineering Lab

[中文](#zh-cn) · [English](#en)

<a id="zh-cn"></a>

## 中文

从工具调用到任务规划、检索增强与迭代研究的 Python 项目集合。项目直接组织模型请求、工具执行和状态流转，逐步构建可观察的 Agent 执行流程，并保留不同阶段的实现，便于比较设计演进。

### 项目概览

| 模块 | 主要实现 | 阅读入口 |
|---|---|---|
| Basic Agent | 算术与时间工具，模型调用—工具执行—结果反馈闭环 | [基础版本](basic-agent/) |
| Day 2 | 将 Agent 循环与交互入口分离 | [模块化循环](basic-agent-day2/) |
| Day 3 | 会话消息、执行步数和工具调用状态管理 | [会话与状态](basic-agent-day3/) |
| Day 4 | Planner / Executor 分层，逐步推进任务计划 | [规划与执行](basic-agent-day4/) |
| Day 5 | 网页搜索、本地文件工具、Streamlit 界面与运行日志 | [完整演示入口](basic-agent-day5/) |
| Basic RAG | FAISS 向量检索、BM25、混合召回与重排序 | [检索增强](basic-rag/) |
| Research Agent | 问题拆解、证据收集、充分性判断与迭代研究 | [研究工作流](research-agent/) |

**技术栈：** Python、OpenAI 兼容 SDK、DeepSeek、Tavily、Streamlit、FAISS、Sentence Transformers、BM25。

### 设计重点

- **显式执行流程：** 将模型决策、工具调用、观察结果和后续执行组织为可跟踪的循环。
- **状态与职责分离：** 从单文件演示逐步拆分会话状态、计划生成、执行器、工具和界面。
- **检索与证据：** 对照稠密检索与关键词检索，结合重排序改善上下文选择；研究模块围绕证据充分性决定是否继续检索。
- **运行可观察性：** 记录成功状态、延迟、执行步数及工具活动，为定位失败提供依据。

早期版本是有意保留的阶段性实现；各目录使用独立依赖和入口，不需要一次安装所有模块。

### 快速体验

建议从 Day 5 开始。在该目录创建并激活虚拟环境：

```bash
cd basic-agent-day5
python -m venv .venv
# 激活虚拟环境后执行：
python -m pip install -r requirements.txt
```

将 `.env.example` 复制为 `.env`，在编辑器内填写 `DEEPSEEK_API_KEY`、`DEEPSEEK_MODEL` 和 `TAVILY_API_KEY`，然后启动：

```bash
python src/main.py
# 或启动图形界面：
python -m streamlit run src/app.py
```

密钥只保存在本地环境中，不要提交 `.env`。其余模块的启动步骤见各自 README。

### 评估与适用范围

Day 5 的 `eval/evaluate.py` 汇总已有运行日志，不会自动执行 `eval/tasks.json`，也不能把运行成功率直接当作答案正确率。本仓库尚未提供覆盖各模块的统一质量基准。

这些模块是本地工程原型。文件工具没有安全沙盒，Streamlit 演示没有应用级认证，不能原样部署为公网服务；RAG 效果受语料和检索模型影响。仓库保留代码、输入语料及少量示例记录，生成索引需要在本地重建。

---

<a id="en"></a>

## English

A progression of Python projects exploring tool use, planning, retrieval-augmented generation and evidence-driven research with a DeepSeek-compatible client.

### Projects

| Project | Focus |
|---|---|
| [Basic agent](basic-agent/) | Calculator/time tool loop |
| [Day 2](basic-agent-day2/) | Agent-loop modularization |
| [Day 3](basic-agent-day3/) | Conversation memory and execution-state tracking |
| [Day 4](basic-agent-day4/) | Planning and execution |
| [Day 5](basic-agent-day5/) | Search, local files, Streamlit and run evaluation |
| [Basic RAG](basic-rag/) | Dense + BM25 retrieval and reranking |
| [Research agent](research-agent/) | Evidence collection, sufficiency evaluation and iterative research |

Each project is independently runnable; follow its README and install its own `requirements.txt`. Earlier days are intentional learning milestones, not accidental duplicates.

### Start with Day 5

```bash
cd basic-agent-day5
python -m venv .venv
# Activate .venv for your shell.
python -m pip install -r requirements.txt
# Copy .env.example to .env and enter keys in your editor.
python src/main.py
# Optional UI:
python -m streamlit run src/app.py
```

`DEEPSEEK_API_KEY` is required for model calls; Day 5 and the research agent also require `TAVILY_API_KEY`. Templates contain no credentials. Never publish the `.env` files from a local ZIP.

### Evaluation and limitations

Day 5's `eval/evaluate.py` summarizes saved run logs (success, latency and tool activity); it is not a rigorous correctness benchmark. Small historical examples are not evidence of production reliability. RAG quality depends on the supplied documents and model/index compatibility.

These are local learning prototypes. File tools are not sandboxed, and the Streamlit demo has no application authentication. Do not deploy it publicly as-is. Generated indexes and output notes are omitted; the input corpus and index builder remain available.
