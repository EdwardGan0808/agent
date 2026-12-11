import json

from tools import execute_tool


def execute_plan(
    client,
    model,
    tools,
    state,
    max_steps=20,
):

    messages = state["messages"]

    while (
        state["current_plan_step"]
        < len(state["plan"])
    ):

        current_index = (
            state["current_plan_step"]
        )

        current_task = (
            state["plan"][current_index]
        )

        print(
            f"\n========== Plan Step "
            f"{current_index + 1} =========="
        )

        print(
            f"Current Task: {current_task}"
        )

        task_completed = False

        for _ in range(max_steps):

            state["step_count"] += 1

            executor_prompt = (
                "You are executing one step "
                "of a larger plan.\n\n"
                f"Full plan:\n"
                f"{state['plan']}\n\n"
                f"Current step:\n"
                f"{current_task}\n\n"
                f"Completed steps:\n"
                f"{state['completed_steps']}\n\n"
                "Complete ONLY the current step. "
                "Use tools if necessary."
            )

            messages.append(
                {
                    "role": "user",
                    "content": executor_prompt,
                }
            )

            response = (
                client.chat.completions.create(
                    model=model,
                    messages=messages,
                    tools=tools,
                    tool_choice="auto",
                )
            )

            assistant_message = (
                response.choices[0].message
            )

            messages.append(
                assistant_message
            )

            if not assistant_message.tool_calls:

                result = (
                    assistant_message.content
                )

                print(
                    f"Step Result: {result}"
                )

                state["completed_steps"].append(
                    {
                        "step": current_task,
                        "result": result,
                    }
                )

                state["current_plan_step"] += 1

                task_completed = True

                break

            for tool_call in (
                assistant_message.tool_calls
            ):

                state["tool_call_count"] += 1

                tool_name = (
                    tool_call.function.name
                )
                
                state["tools_used"].append(
                    tool_name
                )

                state["last_tool"] = (
                    tool_name
                )

                arguments = json.loads(
                    tool_call.function.arguments
                )

                print(
                    f"Action: {tool_name}"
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

                    state["tool_errors"] += 1
                    
                    tool_result = (
                        f"Tool execution error: "
                        f"{error}"
                    )

                print(
                    f"Observation: "
                    f"{tool_result}"
                )

                messages.append(
                    {
                        "role": "tool",
                        "tool_call_id": (
                            tool_call.id
                        ),
                        "content": (
                            str(tool_result)
                        ),
                    }
                )

        if not task_completed:

            raise RuntimeError(
                "Failed to complete plan step."
            )

    return generate_final_answer(
        client,
        model,
        state,
    )
    
def generate_final_answer(
    client,
    model,
    state,
):

    summary_prompt = f"""
The full task has been completed.

Original plan:
{state["plan"]}

Completed steps:
{state["completed_steps"]}

Provide a concise final answer to the user.
"""

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a helpful AI assistant."
                ),
            },
            {
                "role": "user",
                "content": summary_prompt,
            },
        ],
    )

    final_answer = (
        response.choices[0].message.content
    )

    print("\n========== Final Answer ==========")
    print(final_answer)

    return final_answer