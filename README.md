# Agent Engineering Lab

A progression of Python projects exploring tool use, planning, retrieval-augmented generation and evidence-driven research with a DeepSeek-compatible client.

## Projects

| Project | Focus |
|---|---|
| [Basic agent](basic-agent/) | Calculator/time tool loop |
| [Day 2](basic-agent-day2/) | Agent-loop modularization |
| [Day 3](basic-agent-day3/) | Iterative agent exercise |
| [Day 4](basic-agent-day4/) | Planning and execution |
| [Day 5](basic-agent-day5/) | Search, local files, Streamlit and run evaluation |
| [Basic RAG](basic-rag/) | Dense + BM25 retrieval and reranking |
| [Research agent](research-agent/) | Evidence collection, sufficiency evaluation and iterative research |

Each project is independently runnable; follow its README and install its own `requirements.txt`. Earlier days are intentional learning milestones, not accidental duplicates.

## Start with Day 5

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

## Evaluation and limitations

Day 5's `eval/evaluate.py` summarizes saved run logs (success, latency and tool activity); it is not a rigorous correctness benchmark. Small historical examples are not evidence of production reliability. RAG quality depends on the supplied documents and model/index compatibility.

These are local learning prototypes. File tools are not sandboxed, and the Streamlit demo has no application authentication. Do not deploy it publicly as-is. Generated indexes and output notes are omitted; the input corpus and index builder remain available.

## Repository maintenance

Personal career-planning notes were removed from the project tree; the original supplied ZIP remains the backup. Only code, project documentation, inputs and small illustrative records are retained.
