# basic-agent-day5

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
