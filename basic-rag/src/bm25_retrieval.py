import json
import re
from pathlib import Path

from rank_bm25 import BM25Okapi


# =========================
# Paths
# =========================

PROJECT_ROOT = (
    Path(__file__)
    .resolve()
    .parent
    .parent
)


CHUNKS_FILE = (
    PROJECT_ROOT
    / "index"
    / "chunks.json"
)


# =========================
# Load documents
# =========================

with CHUNKS_FILE.open(
    "r",
    encoding="utf-8",
) as f:

    documents = json.load(f)


# =========================
# Simple tokenizer
# =========================

def tokenize(text: str):

    text = text.lower()

    tokens = re.findall(
        r"\b\w+\b",
        text,
    )

    return tokens


# =========================
# Tokenize all chunks
# =========================

tokenized_corpus = []

for document in documents:

    tokens = tokenize(
        document["text"]
    )

    tokenized_corpus.append(
        tokens
    )


# =========================
# Build BM25 index
# =========================

bm25 = BM25Okapi(
    tokenized_corpus
)


# =========================
# Retrieve
# =========================

def retrieve_bm25(
    query: str,
    top_k: int = 3,
):

    query_tokens = tokenize(
        query
    )

    scores = bm25.get_scores(
        query_tokens
    )


    ranked_indices = sorted(
        range(len(scores)),
        key=lambda i: scores[i],
        reverse=True,
    )


    results = []


    for index_id in ranked_indices[:top_k]:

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

            "score": float(
                scores[index_id]
            ),
        })


    return results


# =========================
# Test
# =========================

if __name__ == "__main__":

    query = input(
        "Query: "
    ).strip()


    results = retrieve_bm25(
        query,
        top_k=3,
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
            f"BM25 Score: "
            f"{result['score']:.4f}"
        )

        print(
            result["text"]
        )