
import copy
import hashlib
import re

from urllib.parse import urlsplit, urlunsplit

from researcher import research_subquestion
from evaluator import evaluate_research_results
from sufficiency import assess_subquestion_sufficiency


# =========================
# Research Loop Parameters
# =========================

MAX_ROUNDS = 2

MAX_QUERIES_PER_ROUND = 2

MAX_RESULTS_PER_QUERY = 3


# =========================
# Evidence Deduplication
# =========================

def get_evidence_key(evidence: dict) -> str:
    """
    Generate a key for detecting duplicate evidence.

    Priority:
    1. URL
    2. Content hash
    3. Title / evidence hash
    """

    url = str(
        evidence.get("url", "")
    ).strip()

    if url:

        parsed = urlsplit(url)

        if parsed.netloc:

            normalized_url = urlunsplit((
                parsed.scheme.lower(),
                parsed.netloc.lower(),
                parsed.path.rstrip("/") or "/",
                parsed.query,
                "",
            ))

        else:
            normalized_url = url.lower()

        return "url:" + normalized_url

    content = re.sub(
        r"\s+",
        " ",
        str(evidence.get("content", "")),
    ).strip().lower()

    if content:

        content_hash = hashlib.sha256(
            content.encode("utf-8")
        ).hexdigest()

        return "content:" + content_hash

    title = str(
        evidence.get("title", "")
    ).strip().lower()

    return "title:" + title


# =========================
# Normalize Follow-up Queries
# =========================

def normalize_queries(
    queries,
    max_queries: int,
    seen_queries: set,
):
    """
    Remove empty and duplicate queries.
    """

    if isinstance(queries, str):
        queries = [queries]

    if not isinstance(queries, list):
        return []

    normalized = []

    for query in queries:

        if not isinstance(query, str):
            continue

        query = query.strip()

        if not query:
            continue

        query_key = query.casefold()

        if query_key in seen_queries:
            continue

        if query_key in {
            item.casefold()
            for item in normalized
        }:
            continue

        normalized.append(query)

        if len(normalized) >= max_queries:
            break

    return normalized


# =========================
# Main Research Loop
# =========================

def run_research_loop(
    assessed_results: list,
    max_rounds: int = MAX_ROUNDS,
    max_queries_per_round: int = MAX_QUERIES_PER_ROUND,
    max_results_per_query: int = MAX_RESULTS_PER_QUERY,
):
    """
    Execute iterative research for insufficient subquestions.

    Workflow:

    1. Find insufficient subquestions.
    2. Read follow-up queries.
    3. Search new evidence using Tavily.
    4. Deduplicate evidence.
    5. Evaluate only new evidence.
    6. Merge old and new evidence.
    7. Reassess sufficiency.
    8. Repeat until a stopping condition is reached.
    """

    results = copy.deepcopy(
        assessed_results
    )

    # =========================
    # Initialize Statistics
    # =========================

    evaluation_statistics = {
        "total": 0,
        "successful": 0,
        "failed": 0,
    }

    loop_statistics = {
        "rounds_executed": 0,
        "queries_attempted": 0,
        "new_evidence": 0,
        "duplicates_skipped": 0,
    }

    # Track queries and evidence separately
    # for every subquestion.

    seen_queries_by_index = {}

    existing_keys_by_index = {}

    # =========================
    # Initialize Each Subquestion
    # =========================

    for index, item in enumerate(results):

        item.setdefault(
            "evidence",
            [],
        )

        sufficiency = item.get(
            "sufficiency",
            {},
        )

        if sufficiency.get("status") == "error":

            status = "sufficiency_error"

        elif sufficiency.get("sufficient") is True:

            status = "already_sufficient"

        else:

            status = "pending"

        item["research_loop"] = {
            "status": status,
            "rounds_attempted": 0,
            "queries_executed": [],
            "new_evidence_count": 0,
            "duplicates_skipped": 0,
            "errors": [],
        }

        seen_queries_by_index[index] = set()

        existing_keys_by_index[index] = {
            get_evidence_key(evidence)
            for evidence in item["evidence"]
        }

    # =========================
    # Iterative Research
    # =========================

    for round_number in range(
        1,
        max_rounds + 1,
    ):

        print(
            f"\n{'=' * 12} "
            f"Research Round {round_number} "
            f"{'=' * 12}"
        )

        any_query_attempted = False

        any_new_evidence = False

        for index, item in enumerate(results):

            subquestion = item["subquestion"]

            sufficiency = item["sufficiency"]

            loop_info = item["research_loop"]

            # -------------------------
            # Skip completed tasks
            # -------------------------

            if loop_info["status"] in {
                "already_sufficient",
                "sufficient",
                "stopped_no_queries",
                "stopped_no_new_evidence",
                "search_error",
                "sufficiency_error",
            }:
                continue

            if sufficiency.get("sufficient") is True:

                loop_info["status"] = "sufficient"
                continue

            # -------------------------
            # Get Follow-up Queries
            # -------------------------

            queries = normalize_queries(
                queries=sufficiency.get(
                    "follow_up_queries",
                    [],
                ),
                max_queries=max_queries_per_round,
                seen_queries=seen_queries_by_index[index],
            )

            if not queries:

                loop_info["status"] = (
                    "stopped_no_queries"
                )

                print(
                    f"\nSubquestion {index + 1}: "
                    "No new search queries."
                )

                continue

            print(
                f"\nSubquestion {index + 1}: "
                f"{subquestion}"
            )

            # -------------------------
            # Search New Evidence
            # -------------------------

            new_raw_evidence = []

            successful_searches = 0

            round_errors = []

            for query in queries:

                print(
                    f"\nFollow-up Query: {query}"
                )

                seen_queries_by_index[index].add(
                    query.casefold()
                )

                loop_info["queries_executed"].append(
                    {
                        "round": round_number,
                        "query": query,
                    }
                )

                loop_statistics[
                    "queries_attempted"
                ] += 1

                any_query_attempted = True

                try:

                    search_result = research_subquestion(
                        subquestion=query,
                        max_results=max_results_per_query,
                    )

                    successful_searches += 1

                except Exception as error:

                    error_message = (
                        f"Search failed for '{query}': "
                        f"{error}"
                    )

                    print(error_message)

                    round_errors.append(
                        error_message
                    )

                    loop_info["errors"].append(
                        error_message
                    )

                    continue

                for evidence in search_result.get(
                    "evidence",
                    [],
                ):

                    enriched_evidence = {
                        **evidence,
                        "search_query": query,
                        "research_round": round_number,
                    }

                    evidence_key = get_evidence_key(
                        enriched_evidence
                    )

                    # Skip previously collected evidence.
                    if evidence_key in existing_keys_by_index[index]:

                        loop_info[
                            "duplicates_skipped"
                        ] += 1

                        loop_statistics[
                            "duplicates_skipped"
                        ] += 1

                        continue

                    existing_keys_by_index[index].add(
                        evidence_key
                    )

                    new_raw_evidence.append(
                        enriched_evidence
                    )

            # -------------------------
            # Check Search Results
            # -------------------------

            if not new_raw_evidence:

                if successful_searches == 0 and round_errors:

                    loop_info["status"] = "search_error"

                else:

                    loop_info["status"] = (
                        "stopped_no_new_evidence"
                    )

                print(
                    "No new evidence found."
                )

                continue

            print(
                f"\nNew evidence found: "
                f"{len(new_raw_evidence)}"
            )

            loop_info["rounds_attempted"] = (
                round_number
            )

            # -------------------------
            # Evaluate New Evidence
            # -------------------------

            print(
                "\nEvaluating new evidence..."
            )

            evaluation_output = (
                evaluate_research_results(
                    [
                        {
                            "subquestion": subquestion,
                            "evidence": new_raw_evidence,
                        }
                    ]
                )
            )

            new_evaluated_evidence = (
                evaluation_output["results"][0]["evidence"]
            )

            new_statistics = (
                evaluation_output["statistics"]
            )

            for key in evaluation_statistics:

                evaluation_statistics[key] += (
                    new_statistics[key]
                )

            # -------------------------
            # Merge Old + New Evidence
            # -------------------------

            item["evidence"].extend(
                new_evaluated_evidence
            )

            added_count = len(
                new_evaluated_evidence
            )

            loop_info[
                "new_evidence_count"
            ] += added_count

            loop_statistics[
                "new_evidence"
            ] += added_count

            any_new_evidence = True

            print(
                f"Total evidence for this "
                f"subquestion: {len(item['evidence'])}"
            )

            # -------------------------
            # Reassess Sufficiency
            # -------------------------

            print(
                "\nReassessing sufficiency..."
            )

            try:

                updated_sufficiency = (
                    assess_subquestion_sufficiency(
                        subquestion=subquestion,
                        evidence_list=item["evidence"],
                    )
                )

                updated_sufficiency["status"] = (
                    "completed"
                )

                item["sufficiency"] = (
                    updated_sufficiency
                )

                if updated_sufficiency["sufficient"]:

                    loop_info["status"] = (
                        "sufficient"
                    )

                    print(
                        "Evidence is now sufficient."
                    )

                else:

                    loop_info["status"] = "pending"

                    print(
                        "Evidence is still insufficient."
                    )

            except Exception as error:

                print(
                    f"Sufficiency reassessment failed: {error}"
                )

                item["sufficiency"] = {
                    "sufficient": False,
                    "coverage_summary": "",
                    "covered_aspects": [],
                    "missing_aspects": [],
                    "follow_up_queries": [],
                    "reason": str(error),
                    "status": "error",
                }

                loop_info["status"] = (
                    "sufficiency_error"
                )

                loop_info["errors"].append(
                    str(error)
                )

        # =========================
        # Round Statistics
        # =========================

        if any_query_attempted:

            loop_statistics[
                "rounds_executed"
            ] += 1

        print(
            f"\nRound {round_number} completed."
        )

        # Stop if no new evidence was collected
        # anywhere during this round.

        if not any_query_attempted:

            print(
                "No further research tasks."
            )

            break

        if not any_new_evidence:

            print(
                "No new evidence collected. "
                "Stopping research loop."
            )

            break

    # =========================
    # Final Status
    # =========================

    for item in results:

        loop_info = item["research_loop"]

        if loop_info["status"] == "pending":

            loop_info["status"] = (
                "max_rounds_reached"
            )

        print(
            f"\nFinal status: "
            f"{loop_info['status']}"
        )

    # =========================
    # Return Results
    # =========================

    return {
        "results": results,

        "statistics": evaluation_statistics,

        "loop_statistics": loop_statistics,
    }
