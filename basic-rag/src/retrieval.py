import json
from pathlib import Path

import faiss
import numpy as np
from sentence_transformers import (
    SentenceTransformer,
)


# =========================
# Configuration
# =========================

EMBEDDING_MODEL_NAME = (
    "sentence-transformers/"
    "all-MiniLM-L6-v2"
)


# =========================
# Project paths
# =========================

PROJECT_ROOT = (
    Path(__file__)
    .resolve()
    .parent
    .parent
)


INDEX_FILE = (
    PROJECT_ROOT
    / "index"
    / "vectors.faiss"
)


CHUNKS_FILE = (
    PROJECT_ROOT
    / "index"
    / "chunks.json"
)


# =========================
# Check files
# =========================

if not INDEX_FILE.exists():

    raise FileNotFoundError(
        "FAISS index not found. "
        "Run build_index.py first."
    )


if not CHUNKS_FILE.exists():

    raise FileNotFoundError(
        "Chunk metadata not found. "
        "Run build_index.py first."
    )


# =========================
# Load embedding model
# =========================

embedding_model = SentenceTransformer(
    EMBEDDING_MODEL_NAME
)


# =========================
# Load FAISS
# =========================

index = faiss.read_index(
    str(INDEX_FILE)
)


# =========================
# Load metadata
# =========================

with CHUNKS_FILE.open(
    "r",
    encoding="utf-8",
) as f:

    documents = json.load(f)


# =========================
# Retriever
# =========================

def retrieve(
    query: str,
    top_k: int = 3,
    threshold: float = 0.30,
):

    """
    Retrieve relevant chunks from FAISS.

    Returns only chunks with similarity
    >= threshold.
    """

    # -------------------------
    # Query embedding
    # -------------------------

    query_embedding = (
        embedding_model.encode(
            [query],
            normalize_embeddings=True,
        )
    )


    query_embedding = np.asarray(
        query_embedding,
        dtype="float32",
    )


    # -------------------------
    # Avoid asking FAISS for
    # more results than exist
    # -------------------------

    search_k = min(
        top_k,
        index.ntotal,
    )


    # -------------------------
    # FAISS search
    # -------------------------

    scores, indices = index.search(
        query_embedding,
        search_k,
    )


    results = []


    # scores.shape:
    #
    # (1, top_k)
    #
    # because we currently submit
    # one query at a time


    for score, index_id in zip(
        scores[0],
        indices[0],
    ):

        score = float(score)

        index_id = int(index_id)


        # -------------------------
        # Safety check
        # -------------------------

        if index_id < 0:
            continue


        # -------------------------
        # Similarity threshold
        # -------------------------

        if score < threshold:  
            continue


        document = documents[
            index_id
        ]


        results.append({
            "chunk_id": document[
                "chunk_id"
            ],

            "source": document[
                "source"
            ],

            "text": document[
                "text"
            ],

            "score": score,
        })


    return results


# =========================
# Test retrieval
# =========================

if __name__ == "__main__":

    while True:

        query = input(
            "\nQuery: "
        ).strip()

        if query.lower() in {
            "q",
            "quit",
            "exit",
        }:
            break

        results = retrieve(
            query,
            top_k=3,
            threshold=0.30,
        )

        for result in results:

            print(
                f"\nChunk ID: "
                f"{result['chunk_id']}"
            )

            print(
                f"Score: "
                f"{result['score']:.4f}"
            )

            print(
                result["text"]
            )