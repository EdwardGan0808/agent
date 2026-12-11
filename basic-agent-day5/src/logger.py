import json
from datetime import datetime
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent

LOG_FILE = (
    PROJECT_ROOT
    / "logs"
    / "agent_runs.jsonl"
)


def save_run_log(run_data: dict):

    LOG_FILE.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    run_data["timestamp"] = (
        datetime.now().isoformat()
    )

    with LOG_FILE.open(
        "a",
        encoding="utf-8",
    ) as f:

        f.write(
            json.dumps(
                run_data,
                ensure_ascii=False,
            )
            + "\n"
        )