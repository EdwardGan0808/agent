
import json
import re

from config import client, MODEL


def parse_json_response(content: str) -> dict:
    """
    Parse a JSON object returned by the LLM.
    Handles responses wrapped in Markdown code fences.
    """

    content = content.strip()

    # Remove optional Markdown code fences.
    if content.startswith("```"):
        content = re.sub(
            r"^```(?:json)?\s*",
            "",
            content,
            count=1,
            flags=re.IGNORECASE,
        )
        content = re.sub(
            r"\s*```$",
            "",
            content,
            count=1,
        )

    # Extract the JSON object.
    match = re.search(
        r"\{.*\}",
        content,
        flags=re.DOTALL,
    )

    if not match:
        raise ValueError(
            f"No JSON object found in response: {content}"
        )

    return json.loads(match.group(0))


def evaluate_evidence(
    subquestion: str,
    evidence: dict,
) -> dict:
    """
    Evaluate one search result against a subquestion.

    Returns:
        relevant: whether the evidence directly helps
        quality: high, medium, or low
        reason: explanation of the evaluation
        key_claim: the main useful claim in the evidence
    """

    title = evidence.get("title", "")
    url = evidence.get("url", "")
    content = evidence.get("content", "")
    search_score = evidence.get("score")

    prompt = f"""
You are an evidence evaluation component
in a research agent.

Evaluate the supplied search result against
the specific research subquestion.

Evaluate only the supplied title, URL, and content.
Do not invent facts or claim to have opened the URL.

Definitions:

1. relevant:
   true if the content directly helps answer
   the subquestion.
   false if it is unrelated or only shares
   superficial keywords.

2. quality:
   "high" if the passage contains specific,
   substantive information that helps answer
   the subquestion.
   "medium" if it provides partial or general
   information.
   "low" if it is vague, mostly promotional,
   weakly supported, or not useful.

Important:
- Search score is not a measure of factual truth.
- Do not assume a source is trustworthy just
  because its title or URL looks authoritative.
- Judge the usefulness of the supplied passage,
  not facts you remember from elsewhere.
- If the passage is insufficient, say so.

Return valid JSON only, using this schema:

{{
    "relevant": true,
    "quality": "high",
    "reason": "Brief explanation",
    "key_claim": "The main useful claim, or empty string"
}}

Research subquestion:
{subquestion}

Evidence title:
{title}

Evidence URL:
{url}

Search score:
{search_score}

Evidence content:
{content[:5000]}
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

    response_text = (
        response.choices[0].message.content
    )

    if not response_text:
        raise ValueError(
            "The model returned an empty response."
        )

    result = parse_json_response(response_text)

    # Validate and normalize the model output.
    relevant_value = result.get("relevant", False)

    if isinstance(relevant_value, str):
        relevant = (
            relevant_value.strip().lower() == "true"
        )
    else:
        relevant = relevant_value is True

    quality = str(
        result.get("quality", "low")
    ).strip().lower()

    if quality not in {"high", "medium", "low"}:
        quality = "low"

    return {
        "relevant": relevant,
        "quality": quality,
        "reason": str(result.get("reason", "")),
        "key_claim": str(result.get("key_claim", "")),
    }


def evaluate_research_results(
    research_results: list,
):
    """
    Evaluate every evidence item under every subquestion.

    Preserve original evidence fields and attach
    an evaluation result to each evidence item.
    """

    evaluated_results = []

    total = 0
    successful = 0
    failed = 0

    for question_index, item in enumerate(
        research_results,
        start=1,
    ):

        subquestion = item["subquestion"]

        print(
            f"\nEvaluating Subquestion {question_index}"
        )

        evaluated_item = {
            "subquestion": subquestion,
            "evidence": [],
        }

        for evidence_index, evidence in enumerate(
            item.get("evidence", []),
            start=1,
        ):

            total += 1

            print(
                f"  Evaluating Evidence {evidence_index}..."
            )

            try:

                evaluation = evaluate_evidence(
                    subquestion=subquestion,
                    evidence=evidence,
                )

                evaluation["status"] = "completed"

                successful += 1

            except Exception as error:

                print(
                    f"  Evaluation failed: {error}"
                )

                evaluation = {
                    "status": "error",
                    "error": str(error),
                }

                failed += 1

            # Preserve original evidence.
            evaluated_evidence = {
                **evidence,
                "evaluation": evaluation,
            }

            evaluated_item["evidence"].append(
                evaluated_evidence
            )

        evaluated_results.append(
            evaluated_item
        )

    return {
        "results": evaluated_results,
        "statistics": {
            "total": total,
            "successful": successful,
            "failed": failed,
        },
    }
