
from planner import create_research_plan
from researcher import research_plan
from evaluator import evaluate_research_results
from evidence_store import save_evidence_store
from sufficiency import assess_all_sufficiency
from research_loop import run_research_loop


# =========================
# Display Research Plan
# =========================

def print_research_plan(plan: dict):

    print("\n===== Research Plan =====")

    print("\nOriginal Question:")
    print(plan["original_question"])

    print("\nSubquestions:")

    for index, subquestion in enumerate(
        plan["subquestions"],
        start=1,
    ):

        print(f"{index}. {subquestion}")


# =========================
# Display Evaluation Results
# =========================

def print_evaluation_results(results: list):

    print("\n===== Evaluated Evidence =====")

    for index, item in enumerate(
        results,
        start=1,
    ):

        print(
            f"\n========== Subquestion {index} =========="
        )

        print(item["subquestion"])

        for evidence_index, evidence in enumerate(
            item["evidence"],
            start=1,
        ):

            evaluation = evidence.get(
                "evaluation",
                {},
            )

            print(
                f"\n--- Evidence {evidence_index} ---"
            )

            print(
                "Title:",
                evidence.get("title"),
            )

            print(
                "URL:",
                evidence.get("url"),
            )

            print(
                "Search Query:",
                evidence.get("search_query", "Initial search"),
            )

            print(
                "Research Round:",
                evidence.get("research_round", 0),
            )

            if evaluation.get("status") == "error":

                print(
                    "Evaluation failed:",
                    evaluation.get("error"),
                )

                continue

            print(
                "Relevant:",
                evaluation.get("relevant"),
            )

            print(
                "Quality:",
                evaluation.get("quality"),
            )

            print(
                "Reason:",
                evaluation.get("reason"),
            )

            print(
                "Key Claim:",
                evaluation.get("key_claim"),
            )


# =========================
# Display Sufficiency
# =========================

def print_sufficiency_results(results: list):

    print("\n===== Sufficiency Results =====")

    for index, item in enumerate(
        results,
        start=1,
    ):

        sufficiency = item["sufficiency"]

        print(
            f"\nSubquestion {index}:"
        )

        print(item["subquestion"])

        print(
            "Sufficient:",
            sufficiency["sufficient"],
        )

        print(
            "Coverage:",
            sufficiency["coverage_summary"],
        )

        print(
            "Covered Aspects:",
            sufficiency["covered_aspects"],
        )

        print(
            "Missing Aspects:",
            sufficiency["missing_aspects"],
        )

        print(
            "Follow-up Queries:",
            sufficiency["follow_up_queries"],
        )

        print(
            "Reason:",
            sufficiency["reason"],
        )


# =========================
# Main Research Task
# =========================

def run_research_task(question: str):

    # =========================
    # Step 1: Planning
    # =========================

    print("\n===== Planning =====")

    plan = create_research_plan(
        question
    )

    print_research_plan(plan)

    # =========================
    # Step 2: Initial Research
    # =========================

    print("\n===== Initial Research =====")

    research_results = research_plan(
        plan=plan,
        max_results_per_question=3,
    )

    total_retrieved = sum(
        len(item.get("evidence", []))
        for item in research_results
    )

    print(
        f"\nRetrieved {total_retrieved} initial evidence items."
    )

    # =========================
    # Step 3: Initial Evaluation
    # =========================

    print("\n===== Initial Evidence Evaluation =====")

    evaluation_output = evaluate_research_results(
        research_results
    )

    evaluated_results = evaluation_output[
        "results"
    ]

    initial_statistics = evaluation_output[
        "statistics"
    ]

    # =========================
    # Step 4: Initial Sufficiency
    # =========================

    print("\n===== Initial Sufficiency Assessment =====")

    assessed_results = assess_all_sufficiency(
        evaluated_results
    )

    print_sufficiency_results(
        assessed_results
    )

    # =========================
    # Step 5: Research Loop
    # =========================

    print("\n===== Starting Research Loop =====")

    loop_output = run_research_loop(
        assessed_results=assessed_results,

        max_rounds=2,

        max_queries_per_round=2,

        max_results_per_query=3,
    )

    final_results = loop_output[
        "results"
    ]

    additional_statistics = loop_output[
        "statistics"
    ]

    loop_statistics = loop_output[
        "loop_statistics"
    ]

    # =========================
    # Step 6: Final Statistics
    # =========================

    total_statistics = {
        key: (
            initial_statistics.get(key, 0)
            + additional_statistics.get(key, 0)
        )
        for key in [
            "total",
            "successful",
            "failed",
        ]
    }

    print("\n===== Research Loop Statistics =====")

    print(
        "Rounds Executed:",
        loop_statistics["rounds_executed"],
    )

    print(
        "Queries Attempted:",
        loop_statistics["queries_attempted"],
    )

    print(
        "New Evidence:",
        loop_statistics["new_evidence"],
    )

    print(
        "Duplicates Skipped:",
        loop_statistics["duplicates_skipped"],
    )

    print("\n===== Total Evaluation Statistics =====")

    print(
        "Total:",
        total_statistics["total"],
    )

    print(
        "Successful:",
        total_statistics["successful"],
    )

    print(
        "Failed:",
        total_statistics["failed"],
    )

    # =========================
    # Step 7: Final Results
    # =========================

    print_evaluation_results(
        final_results
    )

    print_sufficiency_results(
        final_results
    )

    # =========================
    # Step 8: Save Evidence Store
    # =========================

    print("\n===== Saving Evidence Store =====")

    output_path = save_evidence_store(
        original_question=question,

        evaluated_results=final_results,

        statistics=total_statistics,
    )

    print(
        "\nEvidence Store:",
        output_path,
    )

    print(
        "\n===== Research Task Completed ====="
    )

    return {
        "question": question,

        "plan": plan,

        "initial_research_results": research_results,

        "evaluated_results": final_results,

        "statistics": total_statistics,

        "loop_statistics": loop_statistics,

        "output_path": str(output_path),
    }


# =========================
# Entry Point
# =========================

def main():

    print("Research Agent")
    print("Type 'q' to quit.")

    while True:

        print()

        question = input(
            "Research Question: "
        ).strip()

        if question.lower() == "q":

            print("\nGoodbye!")
            break

        if not question:

            print(
                "Please enter a research question."
            )

            continue

        try:

            run_research_task(
                question
            )

        except KeyboardInterrupt:

            print(
                "\nTask interrupted by user."
            )

        except Exception as error:

            print(
                "\n===== Research Agent Error ====="
            )

            print(
                f"{type(error).__name__}: {error}"
            )


if __name__ == "__main__":
    main()
