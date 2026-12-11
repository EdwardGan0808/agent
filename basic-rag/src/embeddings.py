from sentence_transformers import SentenceTransformer
import numpy as np


model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)


documents = [
    "AI agents can call external tools.",
    "Machine learning models learn from data.",
    "An agent can use a calculator tool.",
]


document_embeddings = model.encode(
    documents
)


query = "How can agents perform calculations?"


query_embedding = model.encode(
    query
)


def cosine_similarity(a, b):

    return np.dot(a, b) / (
        np.linalg.norm(a)
        *
        np.linalg.norm(b)
    )


scores = []


for document, embedding in zip(
    documents,
    document_embeddings,
):

    score = cosine_similarity(
        query_embedding,
        embedding,
    )

    scores.append(
        (document, score)
    )


scores.sort(
    key=lambda x: x[1],
    reverse=True,
)


for document, score in scores:

    print(
        f"{score:.4f} | {document}"
    )