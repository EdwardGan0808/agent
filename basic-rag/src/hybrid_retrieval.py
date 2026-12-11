from retrieval import retrieve
from bm25_retrieval import retrieve_bm25


def reciprocal_rank_fusion(
    dense_results,
    sparse_results,
    top_k=3,
    rrf_k=60,
):

    fused = {}


    # =========================
    # Dense / FAISS results
    # =========================

    for rank, result in enumerate(
        dense_results,
        start=1,
    ):

        chunk_id = result["chunk_id"]

        if chunk_id not in fused:

            fused[chunk_id] = {
                "chunk_id": chunk_id,
                "source": result["source"],
                "text": result["text"],
                "rrf_score": 0.0,
                "dense_rank": None,
                "bm25_rank": None,
            }


        fused[chunk_id]["rrf_score"] += (
            1 / (rrf_k + rank)
        )

        fused[chunk_id]["dense_rank"] = rank


    # =========================
    # BM25 results
    # =========================

    for rank, result in enumerate(
        sparse_results,
        start=1,
    ):

        chunk_id = result["chunk_id"]

        if chunk_id not in fused:

            fused[chunk_id] = {
                "chunk_id": chunk_id,
                "source": result["source"],
                "text": result["text"],
                "rrf_score": 0.0,
                "dense_rank": None,
                "bm25_rank": None,
            }


        fused[chunk_id]["rrf_score"] += (
            1 / (rrf_k + rank)
        )

        fused[chunk_id]["bm25_rank"] = rank


    # =========================
    # Sort by fused score
    # =========================
    
    final_results = list(
        fused.values()
    )


    final_results.sort(
        key=lambda x: x["rrf_score"],
        reverse=True,
    )


    return final_results[:top_k]


def retrieve_hybrid(
    query,
    top_k=3,
):

    # Retrieve more candidates
    # than final top_k

    candidate_k = top_k * 2


    dense_results = retrieve(
        query=query,
        top_k=candidate_k,
        threshold=0.0,
    )


    sparse_results = retrieve_bm25(
        query=query,
        top_k=candidate_k,
    )


    fused_results = (
        reciprocal_rank_fusion(
            dense_results=dense_results,
            sparse_results=sparse_results,
            top_k=top_k,
        )
    )


    return fused_results


if __name__ == "__main__":

    query = input(
        "Query: "
    ).strip()


    results = retrieve_hybrid(
        query=query,
        top_k=3,
    )


    print(
        "\n===== Hybrid Results ====="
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
            result["text"]
        )