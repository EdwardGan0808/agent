import json


def create_plan(
    client,
    model,
    user_input,
):

    system_prompt = """
You are a planning module for an AI agent.

Your task is to break the user's goal into a short sequence
of concrete executable steps.

Return ONLY valid JSON in this format:

{
    "steps": [
        "step 1",
        "step 2",
        "step 3"
    ]
}

Rules:
- Keep the plan concise.
- Each step should represent one clear action.
- Do not execute the task.
- Do not include explanations outside the JSON.
"""

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": system_prompt,
            },
            {
                "role": "user",
                "content": user_input,
            },
        ],
    )

    content = response.choices[0].message.content

    plan = json.loads(content)

    return plan["steps"]