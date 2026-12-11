# research-agent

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
