import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

from advanced_retrieval import (
    retrieve_with_reranking,
)


# =========================
# Project root
# =========================

PROJECT_ROOT = (
    Path(__file__)
    .resolve()
    .parent
    .parent
)


# =========================
# Environment
# =========================

ENV_FILE = (
    PROJECT_ROOT
    / ".env"
)


load_dotenv(
    ENV_FILE
)


API_KEY = os.getenv(
    "DEEPSEEK_API_KEY"
)


MODEL = os.getenv(
    "DEEPSEEK_MODEL"
)


if not API_KEY:

    raise ValueError(
        "DEEPSEEK_API_KEY "
        "was not found in .env"
    )


if not MODEL:

    raise ValueError(
        "DEEPSEEK_MODEL "
        "was not found in .env"
    )


# =========================
# DeepSeek client
# =========================

client = OpenAI(
    api_key=API_KEY,
    base_url="https://api.deepseek.com",
)


# =========================
# RAG function
# =========================

def answer_question(
    query: str,
    top_k: int = 3,
    threshold: float = 0.30,
):

    # -------------------------
    # Retrieval
    # -------------------------

    results = retrieve_with_reranking(
        query=query,
        top_k=top_k,
    )


    # -------------------------
    # Nothing relevant found
    # -------------------------

    if not results:

        return {
            "answer": (
                "The knowledge base does not "
                "contain enough relevant "
                "information to answer "
                "this question."
            ),

            "sources": [],
        }


    # -------------------------
    # Build context
    # -------------------------

    context_parts = []


    for result in results:

        context_part = (
            f"[Source: "
            f"{result['source']}, "
            f"Chunk: "
            f"{result['chunk_id']}]\n"
            f"{result['text']}"
        )

        context_parts.append(
            context_part
        )


    context = "\n\n".join(
        context_parts
    )


    # -------------------------
    # Prompt
    # -------------------------

    prompt = f"""
You are answering a question using a retrieved knowledge base.

Use only information contained in the provided context.

Do not use outside knowledge.

If the context does not contain enough information,
say that the available context is insufficient.

When using information from the context,
cite the source and chunk ID.

Context:

{context}


Question:

{query}
"""


    # -------------------------
    # Generation
    # -------------------------

    response = (
        client.chat.completions.create(
            model=MODEL,

            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
        )
    )


    answer = (
        response
        .choices[0]
        .message
        .content
    )


    # -------------------------
    # Return structured result
    # -------------------------

    return {
        "answer": answer,
        "sources": results,
    }


# =========================
# CLI
# =========================

if __name__ == "__main__":

    print(
        "Basic RAG"
    )

    print(
        "Type 'q' to quit."
    )


    while True:

        query = input(
            "\nQuestion: "
        ).strip()


        if query.lower() in {
            "q",
            "quit",
            "exit",
        }:

            print("Bye!")

            break


        if not query:
            continue


        result = answer_question(
            query=query,
            top_k=3,
            threshold=0.30,
        )


        # =====================
        # Retrieved evidence
        # =====================

        print(
            "\n===== Retrieved Evidence ====="
        )


        if not result["sources"]:

            print(
                "No relevant evidence found."
            )


        else:

            for source in result[
                "sources"
            ]:

                print(
                    f"\nSource: "
                    f"{source['source']}"
                )

                print(
                    f"Chunk: "
                    f"{source['chunk_id']}"
                )

                print(
                    f"RRF Score: "
                    f"{source['rrf_score']:.6f}"
                )

                print(
                    f"Reranker Score: "
                    f"{source['reranker_score']:.4f}"
                )

                print(
                    source["text"]
                )


        # =====================
        # Final answer
        # =====================

        print(
            "\n===== Answer ====="
        )

        print(
            result["answer"]
        )