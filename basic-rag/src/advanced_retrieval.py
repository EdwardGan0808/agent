from hybrid_retrieval import (
    retrieve_hybrid,
)

from reranker import rerank


def retrieve_with_reranking(
    query,
    top_k=3,
):

    # =========================
    # Stage 1:
    # Hybrid candidate retrieval
    # =========================

    candidates = retrieve_hybrid(
        query=query,
        top_k=6,
    )


    # =========================
    # Stage 2:
    # Cross-Encoder reranking
    # =========================

    results = rerank(
        query=query,
        candidates=candidates,
        top_k=top_k,
    )


    return results


if __name__ == "__main__":

    query = input(
        "Query: "
    ).strip()


    results = (
        retrieve_with_reranking(
            query=query,
            top_k=3,
        )
    )


    print(
        "\n===== Reranked Results ====="
    )


    for result in results:

        print(
            f"\nChunk ID: "
            f"{result['chunk_id']}"
        )

        print(
            f"Source: "
            f"{result['source']}"
        )

        print(
            f"Dense Rank: "
            f"{result['dense_rank']}"
        )

        print(
            f"BM25 Rank: "
            f"{result['bm25_rank']}"
        )

        print(
            f"RRF Score: "
            f"{result['rrf_score']:.6f}"
        )

        print(
            f"Reranker Score: "
            f"{result['reranker_score']:.4f}"
        )

        print(
            result["text"]
        )