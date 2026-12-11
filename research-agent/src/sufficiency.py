
from config import client, MODEL
from evaluator import parse_json_response


def assess_subquestion_sufficiency(
    subquestion: str,
    evidence_list: list,
):
    """
    Evaluate whether the collected evidence
    sufficiently answers one subquestion.
    """

    evidence_context = []

    for index, evidence in enumerate(
        evidence_list,
        start=1,
    ):

        evaluation = evidence.get(
            "evaluation", {}
        )

        # Skip failed evaluations.
        if evaluation.get("status") != "completed":
            continue

        evidence_context.append({
            "id": index,
            "title": evidence.get("title", ""),
            "url": evidence.get("url", ""),
            "content": evidence.get("content", "")[:2500],
            "relevant": evaluation.get("relevant"),
            "quality": evaluation.get("quality"),
            "reason": evaluation.get("reason"),
            "key_claim": evaluation.get("key_claim"),
        })

    prompt = f"""
You are a research evidence sufficiency evaluator.

Your task is to determine whether the collected
evidence is sufficient to answer a research subquestion.

Evaluate the evidence collectively, not individually.

Important rules:

1. Check whether the key aspects of the subquestion
   are adequately covered.

2. Consider relevance and quality of each evidence item.

3. Do not assume that multiple sources repeating
   the same claim provide broad coverage.

4. Identify specific information gaps.

5. Do not invent facts or claim that missing
   information has been verified.

6. A subquestion is sufficient only when its
   important information requirements are adequately
   supported by the supplied evidence.

7. Do not mark evidence as sufficient merely because
   there are several search results.

Return valid JSON only:

{{
    "sufficient": false,
    "coverage_summary": "Brief summary of current coverage",
    "covered_aspects": [
        "Aspect already covered"
    ],
    "missing_aspects": [
        "Information that is still missing"
    ],
    "follow_up_queries": [
        "A specific search query to fill the gap"
    ],
    "reason": "Explain why the evidence is or is not sufficient"
}}

Research subquestion:

{subquestion}

Collected evidence:

{evidence_context}
"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
        temperature=0,
    )

    content = response.choices[0].message.content

    if not content:
        raise ValueError(
            "Empty sufficiency evaluation response."
        )

    result = parse_json_response(content)

    # Validate output.
    sufficient = result.get("sufficient", False)

    if isinstance(sufficient, str):
        sufficient = (
            sufficient.strip().lower() == "true"
        )

    if not isinstance(sufficient, bool):
        raise ValueError(
            "Invalid sufficient field."
        )

    return {
        "sufficient": sufficient,
        "coverage_summary": str(
            result.get("coverage_summary", "")
        ),
        "covered_aspects": result.get(
            "covered_aspects", []
        ),
        "missing_aspects": result.get(
            "missing_aspects", []
        ),
        "follow_up_queries": result.get(
            "follow_up_queries", []
        ),
        "reason": str(
            result.get("reason", "")
        ),
    }


def assess_all_sufficiency(
    evaluated_results: list,
):
    """
    Evaluate evidence sufficiency
    for every subquestion.
    """

    assessed_results = []

    for index, item in enumerate(
        evaluated_results,
        start=1,
    ):

        print(
            f"\nAssessing Subquestion {index}..."
        )

        try:

            sufficiency = assess_subquestion_sufficiency(
                subquestion=item["subquestion"],
                evidence_list=item["evidence"],
            )

        except Exception as error:

            print(
                f"Sufficiency evaluation failed: {error}"
            )

            sufficiency = {
                "sufficient": False,
                "coverage_summary": "",
                "covered_aspects": [],
                "missing_aspects": [],
                "follow_up_queries": [],
                "reason": str(error),
                "status": "error",
            }

        else:
            sufficiency["status"] = "completed"

        assessed_item = {
            **item,
            "sufficiency": sufficiency,
        }

        assessed_results.append(
            assessed_item
        )

    return assessed_results
