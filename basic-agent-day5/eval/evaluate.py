import json
from pathlib import Path


LOG_FILE = Path("logs/agent_runs.jsonl")


def load_logs():

    logs = []

    with LOG_FILE.open(
        "r",
        encoding="utf-8",
    ) as f:

        for line in f:

            line = line.strip()

            if not line:
                continue

            logs.append(
                json.loads(line)
            )

    return logs


def evaluate(logs):

    total_runs = len(logs)

    if total_runs == 0:
        print("No runs found.")
        return

    successful_runs = sum(
        1
        for log in logs
        if log.get("success")
    )

    total_latency = sum(
        log.get("latency_seconds", 0)
        for log in logs
    )

    total_steps = sum(
        log.get("step_count", 0)
        for log in logs
    )

    total_tool_calls = sum(
        log.get("tool_call_count", 0)
        for log in logs
    )

    total_tool_errors = sum(
        log.get("tool_errors", 0)
        for log in logs
    )

    success_rate = (
        successful_runs / total_runs
    )

    avg_latency = (
        total_latency / total_runs
    )

    avg_steps = (
        total_steps / total_runs
    )

    avg_tool_calls = (
        total_tool_calls / total_runs
    )

    if total_tool_calls > 0:
        tool_error_rate = (
            total_tool_errors / total_tool_calls
        )
    else:
        tool_error_rate = 0

    print("\n===== Agent Evaluation =====")
    print(f"Total runs: {total_runs}")
    print(
        f"Success rate: "
        f"{success_rate:.2%}"
    )
    print(
        f"Average latency: "
        f"{avg_latency:.2f}s"
    )
    print(
        f"Average steps: "
        f"{avg_steps:.2f}"
    )
    print(
        f"Average tool calls: "
        f"{avg_tool_calls:.2f}"
    )
    print(
        f"Tool error rate: "
        f"{tool_error_rate:.2%}"
    )


if __name__ == "__main__":

    logs = load_logs()

    evaluate(logs)