import os
import time
from dotenv import load_dotenv
from openai import OpenAI

from planner import create_plan
from agent import execute_plan
from logger import save_run_log

# =========================
# 1. Load environment
# =========================

load_dotenv()

API_KEY = os.getenv("DEEPSEEK_API_KEY")
MODEL = os.getenv("DEEPSEEK_MODEL")


if not API_KEY:
    raise ValueError(
        "DEEPSEEK_API_KEY is missing. "
        "Please add it to your .env file."
    )


# =========================
# 2. Create DeepSeek client
# =========================

client = OpenAI(
    api_key=API_KEY,
    base_url="https://api.deepseek.com",
)


# =========================
# 3. Define tools
# =========================

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "Perform basic arithmetic calculations.",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {
                        "type": "number"
                    },
                    "b": {
                        "type": "number"
                    },
                    "operation": {
                        "type": "string",
                        "enum": [
                            "add",
                            "subtract",
                            "multiply",
                            "divide",
                        ],
                    },
                },
                "required": [
                    "a",
                    "b",
                    "operation",
                ],
            },
        },
    },

    {
        "type": "function",
        "function": {
            "name": "get_current_time",
            "description": "Get the current local date and time.",
            "parameters": {
                "type": "object",
                "properties": {},
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "write_file",
            "description": (
                "Write text content to a local file."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": (
                            "The file path to write to."
                        ),
                    },
                    "content": {
                        "type": "string",
                        "description": (
                            "The text content to save."
                        ),
                    },
                },
                "required": [
                    "path",
                    "content",
                ],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": (
                "Read text content from a local file."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": (
                            "The local file path to read."
                        ),
                    },
                },
                "required": [
                    "path",
                ],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "search_web",
            "description": (
                "Search the web for current or external information."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "The search query.",
                    },
                },
                "required": [
                    "query",
                ],
            },
        },
    },
]


# =========================
# 4. Main loop
# =========================

if __name__ == "__main__":

    print("Plan-and-Execute Agent")
    print("Type 'q' to quit.")

    while True:

        user_input = input("\nYou: ").strip()

        if user_input.lower() in {
            "q",
            "quit",
            "exit",
        }:
            print("Bye!")
            break

        if not user_input:
            continue

        # =========================
        # Step 1: Create plan
        # =========================

        print("\n========== Planning ==========")
        
        start_time = time.perf_counter()

        plan = create_plan(
            client,
            MODEL,
            user_input,
        )

        print("\nGenerated Plan:")

        for i, step in enumerate(
            plan,
            start=1,
        ):
            print(f"{i}. {step}")

        # =========================
        # Step 2: Create state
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
        # Step 3: Execute plan
        # =========================

        try:
            
            
            
            final_answer = execute_plan(
                client,
                MODEL,
                TOOLS,
                state,
            )
            
            latency = (
                time.perf_counter()
                - start_time
            )
            
            success_input = input(
                "\nWas the task successful? (y/n): "
            ).strip().lower()

            success = success_input == "y"
            
            run_log = {
                "task": user_input,
                "plan": state["plan"],
                "completed_steps": state["completed_steps"],
                "step_count": state["step_count"],
                "tool_call_count": state["tool_call_count"],
                "tools_used": state["tools_used"],
                "tool_errors": state["tool_errors"],
                "latency_seconds": latency,
                "success": success,
                "final_answer": final_answer,
            }


            save_run_log(run_log)

        except Exception as error:

            print(
                f"\nAgent Error: {error}"
            )