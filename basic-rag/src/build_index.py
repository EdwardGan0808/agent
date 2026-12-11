import json
from pathlib import Path

import faiss
import numpy as np
from sentence_transformers import (
    SentenceTransformer,
)

from chunking import split_text


# =========================
# Configuration
# =========================

EMBEDDING_MODEL_NAME = (
    "sentence-transformers/"
    "all-MiniLM-L6-v2"
)

CHUNK_SIZE = 80

OVERLAP_SENTENCES = 1


# =========================
# Project paths
# =========================

PROJECT_ROOT = (
    Path(__file__)
    .resolve()
    .parent
    .parent
)


DATA_FILE = (
    PROJECT_ROOT
    / "data"
    / "agent_notes.txt"
)


INDEX_DIR = (
    PROJECT_ROOT
    / "index"
)


INDEX_FILE = (
    INDEX_DIR
    / "vectors.faiss"
)


CHUNKS_FILE = (
    INDEX_DIR
    / "chunks.json"
)


# =========================
# Load document
# =========================

print("Loading document...")

text = DATA_FILE.read_text(
    encoding="utf-8"
)


# =========================
# Chunk document
# =========================

print("Chunking document...")

chunks = split_text(
    text,
    chunk_size=CHUNK_SIZE,
    overlap_sentences=OVERLAP_SENTENCES,
)


print(
    f"Number of chunks: {len(chunks)}"
)


# =========================
# Create metadata
# =========================

documents = []


for chunk_id, chunk in enumerate(
    chunks
):

    document = {
        "chunk_id": chunk_id,
        "source": DATA_FILE.name,
        "text": chunk,
    }

    documents.append(document)


# =========================
# Load embedding model
# =========================

print("Loading embedding model...")

embedding_model = SentenceTransformer(
    EMBEDDING_MODEL_NAME
)


# =========================
# Embed chunks
# =========================

print("Creating embeddings...")

embeddings = embedding_model.encode(
    chunks,
    normalize_embeddings=True,
)


# FAISS expects float32
embeddings = np.asarray(
    embeddings,
    dtype="float32",
)


print(
    "Embedding shape:",
    embeddings.shape,
)


# =========================
# Create FAISS index
# =========================

dimension = embeddings.shape[1]


# IP = Inner Product
#
# Because all embeddings are normalized:
#
# inner product == cosine similarity

index = faiss.IndexFlatIP(
    dimension
)


# =========================
# Add vectors
# =========================

index.add(
    embeddings
)


print(
    "Vectors stored in FAISS:",
    index.ntotal,
)


# =========================
# Create index directory
# =========================

INDEX_DIR.mkdir(
    parents=True,
    exist_ok=True,
)


# =========================
# Save FAISS index
# =========================

faiss.write_index(
    index,
    str(INDEX_FILE),
)


# =========================
# Save text + metadata
# =========================

with CHUNKS_FILE.open(
    "w",
    encoding="utf-8",
) as f:

    json.dump(
        documents,
        f,
        ensure_ascii=False,
        indent=2,
    )


# =========================
# Done
# =========================

print("\n===== Index Built =====")

print(
    f"FAISS index: {INDEX_FILE}"
)

print(
    f"Metadata: {CHUNKS_FILE}"
)