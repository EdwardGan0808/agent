import os

from dotenv import load_dotenv
from openai import OpenAI

from agent import run_agent


load_dotenv()

API_KEY = os.getenv("DEEPSEEK_API_KEY")
MODEL = os.getenv("DEEPSEEK_MODEL")

client = OpenAI(
    api_key=API_KEY,
    base_url="https://api.deepseek.com",
)


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "Perform basic arithmetic.",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {"type": "number"},
                    "b": {"type": "number"},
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
            "description": "Get current local time.",
            "parameters": {
                "type": "object",
                "properties": {},
            },
        },
    },
]

state = {
    "messages": [
        {
            "role": "system",
            "content": (
                "You are a helpful AI agent."
            )
        }
    ],
    "step_count": 0,
    "tool_call_count": 0,
    "last_tool": None,
}


if __name__ == "__main__":

    print("Basic Agent with Memory")
    print("Type 'q' to quit.")

    while True:

        user_input = input(
            "\nYou: "
        ).strip()

        if user_input.lower() in {
            "q",
            "quit",
            "exit",
        }:
            print("Bye!")
            break

        if not user_input:
            continue

        # Save user message
        state["messages"].append(
            {
                "role": "user",
                "content": user_input,
            }
        )

        run_agent(
            client,
            MODEL,
            TOOLS,
            state,
        )