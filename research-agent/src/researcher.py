from pathlib import Path
import os

from dotenv import load_dotenv
from tavily import TavilyClient


PROJECT_ROOT = Path(__file__).resolve().parent.parent

# 优先使用当前项目 .env 中的配置
load_dotenv(
    PROJECT_ROOT / ".env",
    override=True,
)

TAVILY_API_KEY = os.getenv(
    "TAVILY_API_KEY", ""
).strip()

if not TAVILY_API_KEY:
    raise ValueError(
        f"TAVILY_API_KEY is missing. "
        f"Check: {PROJECT_ROOT / '.env'}"
    )

tavily_client = TavilyClient(
    api_key=TAVILY_API_KEY
)


# =========================
# Research one subquestion
# =========================

def research_subquestion(
    subquestion: str,
    max_results: int = 3,
):

    response = tavily_client.search(
        query=subquestion,
        max_results=max_results,
    )


    evidence = []


    for result in response.get(
        "results",
        [],
    ):

        evidence.append(
            {
                "title": result.get(
                    "title",
                    ""
                ),

                "url": result.get(
                    "url",
                    ""
                ),

                "content": result.get(
                    "content",
                    ""
                ),

                "score": result.get(
                    "score",
                    None,
                ),
            }
        )


    return {
        "subquestion": subquestion,
        "evidence": evidence,
    }


# =========================
# Research entire plan
# =========================

def research_plan(
    plan: dict,
    max_results_per_question: int = 3,
):

    research_results = []


    for subquestion in plan[
        "subquestions"
    ]:

        result = research_subquestion(
            subquestion=subquestion,
            max_results=max_results_per_question,
        )


        research_results.append(
            result
        )


    return research_results