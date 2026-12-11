# 混合检索与重排序 RAG | basic-rag

[中文](#zh-cn) · [English](#en)

<a id="zh-cn"></a>

## 中文

针对本地文本构建检索增强问答流程：先切分文档并建立向量索引，再结合稠密检索和关键词召回，通过重排序选择供模型回答使用的上下文。

### 核心实现

- 使用 Sentence Transformers 生成向量，并用 FAISS 建立和查询索引。
- 使用 BM25 进行关键词检索，提供混合检索入口。
- 使用 CrossEncoder 对候选段落重排序，将检索结果交给模型生成回答。

### 本地运行

以下命令在当前子项目目录执行，各子项目使用独立虚拟环境：

```bash
python -m venv .venv
# 激活虚拟环境后：
python -m pip install -r requirements.txt
```

将 `.env.example` 复制为 `.env`，在编辑器中填写 `DEEPSEEK_API_KEY` 与可用的 `DEEPSEEK_MODEL`。真实密钥不要写入代码或提交到 Git。

将输入文本放入 `data/`，下载句子切分资源并构建索引：

```bash
python -m nltk.downloader punkt punkt_tab
python src/build_index.py
```

首次运行会下载嵌入与重排序模型。`index/` 是可重建产物；更换语料或嵌入模型后需重新建立索引。

```bash
python src/main.py
```

### 适用范围

召回和答案质量依赖输入语料、切分策略及模型。当前仓库没有给出可泛化的问答准确率基准。本次文档更新未重新执行外部 API 评测。

---

<a id="en"></a>

## English

Combines dense FAISS retrieval, BM25, hybrid retrieval and cross-encoder reranking.

Run commands from this subproject directory, using its own virtual environment:

```bash
python -m venv .venv
# Activate the environment for your shell.
python -m pip install -r requirements.txt
```

Copy `.env.example` to `.env` and fill the empty key fields locally. Never commit `.env`. The model name is configurable; use one available to your account.

Before starting, add source text under `data/`, download the NLTK sentence resources, and rebuild the derived index:

```bash
python -m nltk.downloader punkt punkt_tab
python src/build_index.py
```

Embedding and reranking models download on first use. The index is generated, not source-controlled.

```bash
python src/main.py
```

This is a learning prototype. Model quality and external API behavior were not re-benchmarked during repository cleanup.
