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


if __name__ == "__main__":

    while True:

        user_input = input("\nYou: ")

        if user_input.lower() in {
            "q",
            "quit",
            "exit",
        }:
            break

        run_agent(
            client,
            MODEL,
            TOOLS,
            user_input,
        )