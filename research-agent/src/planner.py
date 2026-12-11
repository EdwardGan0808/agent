import json

from config import client, MODEL


def create_research_plan(
    question: str,
):

    prompt = f"""
You are a research planning agent.

Your job is to decompose a complex research question
into a small number of focused subquestions.

Rules:

1. Generate 3 to 5 subquestions.
2. Each subquestion should investigate one clear aspect.
3. Avoid duplicate questions.
4. The subquestions together should be sufficient to
   answer the original question.
5. Do not answer the question yet.
6. Return valid JSON only.

Output format:

{{
    "original_question": "...",
    "subquestions": [
        "...",
        "...",
        "..."
    ]
}}

Research question:

{question}
"""


    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
    )


    content = (
        response
        .choices[0]
        .message
        .content
    )


    plan = json.loads(content)

    return plan