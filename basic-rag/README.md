# basic-rag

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
