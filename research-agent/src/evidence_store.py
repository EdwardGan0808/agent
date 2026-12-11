
import json

from pathlib import Path
from datetime import datetime



PROJECT_ROOT = Path(__file__).resolve().parent.parent

OUTPUT_DIR = PROJECT_ROOT / "outputs"


def save_evidence_store(
    original_question: str,
    evaluated_results: list,
    statistics: dict,
):

    # Ensure output directory exists.
    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    # Construct the evidence store.
    evidence_store = {
        "original_question": original_question,

        "created_at": datetime.now().isoformat(
            timespec="seconds"
        ),

        "statistics": statistics,

        "research_results": evaluated_results,
    }

    # Generate filename.
    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    output_path = (
        OUTPUT_DIR /
        f"evidence_store_{timestamp}.json"
    )

    # Save JSON.
    with open(
        output_path,
        "w",
        encoding="utf-8",
    ) as file:

        json.dump(
            evidence_store,
            file,
            indent=4,
            ensure_ascii=False,
        )

    print(
        f"\nEvidence Store saved: {output_path}"
    )

    return output_path
