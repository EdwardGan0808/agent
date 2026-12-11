import time


def run_task(
    client,
    model,
    tools,
    user_input,
    create_plan,
    execute_plan,
):

    # =========================
    # Start timer
    # =========================

    start_time = time.perf_counter()


    # =========================
    # 1. Planner
    # =========================

    plan = create_plan(
        client,
        model,
        user_input,
    )


    # =========================
    # 2. Create state
    # =========================

    state = {
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are a helpful AI agent. "
                    "Execute the given plan step by step. "
                    "Use tools when necessary."
                ),
            },
            {
                "role": "user",
                "content": user_input,
            },
        ],

        "plan": plan,

        "current_plan_step": 0,

        "completed_steps": [],

        "step_count": 0,

        "tool_call_count": 0,

        "tools_used": [],

        "tool_errors": 0,

        "last_tool": None,
    }


    # =========================
    # 3. Execute
    # =========================

    final_answer = execute_plan(
        client,
        model,
        tools,
        state,
    )


    # =========================
    # 4. Metrics
    # =========================

    latency = (
        time.perf_counter()
        - start_time
    )


    # =========================
    # 5. Return result
    # =========================

    return {
        "task": user_input,

        "plan": plan,

        "final_answer": final_answer,

        "latency_seconds": latency,

        "step_count": (
            state["step_count"]
        ),

        "tool_call_count": (
            state["tool_call_count"]
        ),

        "tools_used": (
            state["tools_used"]
        ),

        "tool_errors": (
            state["tool_errors"]
        ),

        "completed_steps": (
            state["completed_steps"]
        ),
    }