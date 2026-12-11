from sentence_transformers import CrossEncoder


# =========================
# Load reranker model
# =========================

reranker = CrossEncoder(
    "cross-encoder/ms-marco-MiniLM-L-6-v2"
)


# =========================
# Rerank
# =========================

def rerank(
    query,
    candidates,
    top_k=3,
):

    if not candidates:
        return []


    # -------------------------
    # Build query-document pairs
    # -------------------------

    pairs = []

    for candidate in candidates:

        pairs.append(
            [
                query,
                candidate["text"],
            ]
        )


    # -------------------------
    # Cross-Encoder scoring
    # -------------------------

    scores = reranker.predict(
        pairs
    )


    # -------------------------
    # Attach score
    # -------------------------

    reranked_results = []


    for candidate, score in zip(
        candidates,
        scores,
    ):

        result = candidate.copy()

        result[
            "reranker_score"
        ] = float(score)

        reranked_results.append(
            result
        )


    # -------------------------
    # Sort
    # -------------------------

    reranked_results.sort(
        key=lambda x: x[
            "reranker_score"
        ],
        reverse=True,
    )


    return reranked_results[:top_k]