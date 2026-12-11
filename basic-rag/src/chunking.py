from pathlib import Path

import nltk
from nltk.tokenize import sent_tokenize
from transformers import AutoTokenizer


MODEL_NAME = (
    "sentence-transformers/"
    "all-MiniLM-L6-v2"
)


tokenizer = AutoTokenizer.from_pretrained(
    MODEL_NAME
)


def count_tokens(text):

    token_ids = tokenizer.encode(
        text,
        add_special_tokens=False,
    )

    return len(token_ids)


def split_text(
    text,
    chunk_size=80,
    overlap_sentences=1,
):

    # 1. Split document into sentences
    sentences = sent_tokenize(text)

    chunks = []

    current_sentences = []

    current_tokens = 0


    for sentence in sentences:

        sentence_tokens = count_tokens(
            sentence
        )


        # If adding this sentence would exceed chunk_size,
        # save current chunk first
        if (
            current_sentences
            and
            current_tokens
            + sentence_tokens
            > chunk_size
        ):

            chunk = " ".join(
                current_sentences
            )

            chunks.append(chunk)


            # Keep last sentence(s) as overlap
            if overlap_sentences > 0:

                current_sentences = (
                    current_sentences[
                        -overlap_sentences:
                    ]
                )

            else:

                current_sentences = []


            current_tokens = sum(
                count_tokens(s)
                for s in current_sentences
            )


        # Add current sentence
        current_sentences.append(
            sentence
        )

        current_tokens += (
            sentence_tokens
        )


    # Add the final chunk
    if current_sentences:

        chunk = " ".join(
            current_sentences
        )

        chunks.append(chunk)


    return chunks


if __name__ == "__main__":

    file_path = Path(
        "data/agent_notes.txt"
    )

    text = file_path.read_text(
        encoding="utf-8"
    )

    chunks = split_text(
        text,
        chunk_size=80,
        overlap_sentences=1,
    )


    for i, chunk in enumerate(
        chunks,
        start=1,
    ):

        print(
            f"\n--- Chunk {i} ---"
        )

        print(
            f"Tokens: "
            f"{count_tokens(chunk)}"
        )

        print(chunk)