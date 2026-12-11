import json

from tools import execute_tool


def run_agent(client, model, tools, user_input):
    messages = [
        {
            "role": "system",
            "content": (
                "You are a tool-using AI agent. "
                "Decide what action to take based on the user's goal "
                "and previous tool observations."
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

        # 1. Decide next action
        response = client.chat.completions.create(
            model=model,
            messages=messages,
            tools=tools,
            tool_choice="auto",
        )

        assistant_message = response.choices[0].message

        # Save model decision
        messages.append(assistant_message)

        # 2. If no action/tool is needed -> finish
        if not assistant_message.tool_calls:

            final_answer = assistant_message.content

            print("\nFinal Answer:")
            print(final_answer)

            return {
                "answer": final_answer,
                "messages": messages,
            }

        # 3. Execute actions
        for tool_call in assistant_message.tool_calls:

            tool_name = tool_call.function.name
            arguments = json.loads(
                tool_call.function.arguments
            )

            print(f"Action: {tool_name}")
            print(f"Action Input: {arguments}")

            try:
                tool_result = execute_tool(
                    tool_name,
                    arguments,
                )

            except Exception as error:
                tool_result = (
                    f"Tool execution error: {error}"
                )

            print(f"Observation: {tool_result}")

            # 4. Add observation back to state
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": str(tool_result),
                }
            )

    raise RuntimeError(
        "Agent exceeded maximum steps."
    )