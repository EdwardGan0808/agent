import json

from tools import execute_tool


def run_agent(
    client,
    model,
    tools,
    state,
    max_steps=10,
):

    messages = state["messages"]

    for step in range(max_steps):

        state["step_count"] += 1

        print(
            f"\n========== Agent Step "
            f"{step + 1} =========="
        )

        response = client.chat.completions.create(
            model=model,
            messages=messages,
            tools=tools,
            tool_choice="auto",
        )

        assistant_message = (
            response.choices[0].message
        )

        messages.append(
            assistant_message
        )

        if not assistant_message.tool_calls:

            final_answer = (
                assistant_message.content
            )

            print("\nAgent Final Answer:")
            print(final_answer)

            return final_answer

        for tool_call in (
            assistant_message.tool_calls
        ):

            state["tool_call_count"] += 1

            tool_name = (
                tool_call.function.name
            )

            state["last_tool"] = tool_name

            arguments = json.loads(
                tool_call.function.arguments
            )

            print(
                f"\nAction: {tool_name}"
            )

            print(
                f"Action Input: {arguments}"
            )

            try:

                tool_result = execute_tool(
                    tool_name,
                    arguments,
                )

            except Exception as error:

                tool_result = (
                    f"Tool execution error: {error}"
                )

            print(
                f"Observation: {tool_result}"
            )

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