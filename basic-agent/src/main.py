import json
import os

from dotenv import load_dotenv
from openai import OpenAI

from tools import execute_tool


# =========================
# 1. Load environment
# =========================

load_dotenv()

API_KEY = os.getenv("DEEPSEEK_API_KEY")
MODEL = os.getenv("DEEPSEEK_MODEL", "deepseek-flash")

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
            "description": (
                "Perform basic arithmetic calculations. "
                "Use this tool when the user asks for addition, "
                "subtraction, multiplication, or division."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {
                        "type": "number",
                        "description": "The first number.",
                    },
                    "b": {
                        "type": "number",
                        "description": "The second number.",
                    },
                    "operation": {
                        "type": "string",
                        "enum": [
                            "add",
                            "subtract",
                            "multiply",
                            "divide",
                        ],
                        "description": "The arithmetic operation.",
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
            "description": (
                "Get the current local date and time "
                "from the computer running the agent."
            ),
            "parameters": {
                "type": "object",
                "properties": {},
            },
        },
    },
]


# =========================
# 4. Agent
# =========================

def run_agent(user_input: str):
    """
    Run a simple tool-calling agent.
    """

    messages = [
        {
            "role": "system",
            "content": (
                "You are a helpful AI agent. "
                "You can use external tools when needed. "
                "Use tools instead of guessing when a suitable tool exists."
            ),
        },
        {
            "role": "user",
            "content": user_input,
        },
    ]

    max_steps = 10

    for step in range(max_steps):

        print(f"\n========== Agent Step {step + 1} ==========")

        # Ask the LLM what to do next
        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            tools=TOOLS,
            tool_choice="auto",
        )

        assistant_message = response.choices[0].message

        # Save the assistant response
        messages.append(assistant_message)

        # =========================
        # No tool call -> final answer
        # =========================

        if not assistant_message.tool_calls:

            final_answer = assistant_message.content

            print("\nAgent Final Answer:")
            print(final_answer)

            return final_answer

        # =========================
        # Tool call exists
        # =========================

        for tool_call in assistant_message.tool_calls:

            tool_name = tool_call.function.name

            arguments = json.loads(
                tool_call.function.arguments
            )

            print(f"\nTool requested: {tool_name}")
            print(f"Arguments: {arguments}")

            try:

                tool_result = execute_tool(
                    tool_name,
                    arguments,
                )

            except Exception as error:

                tool_result = f"Tool execution error: {error}"

            print(f"Tool result: {tool_result}")

            # Send tool result back to the LLM
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": str(tool_result),
                }
            )

    raise RuntimeError(
        "Agent exceeded the maximum number of steps."
    )


# =========================
# 5. Command line interface
# =========================

if __name__ == "__main__":

    print("Basic DeepSeek Agent")
    print("Type 'exit' to quit.")

    while True:

        user_input = input("\nYou: ").strip()

        if user_input.lower() in {
            "exit",
            "quit",
            "q",
        }:
            print("Bye!")
            break

        if not user_input:
            continue

        try:
            run_agent(user_input)

        except Exception as error:
            print(f"\nError: {error}")