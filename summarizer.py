import re
from typing import List

import numpy as np
from sentence_transformers import SentenceTransformer

MODEL_NAME = "all-MiniLM-L6-v2"
_model = SentenceTransformer(MODEL_NAME)


def split_sentences(text: str) -> List[str]:
    text = re.sub(r"\s+", " ", text).strip()
    if not text:
        return []
    sentences = re.split(r"(?<=[.!?])\s+", text)
    return [s.strip() for s in sentences if s.strip()]


def summarize_text(text: str, ratio: float = 0.35) -> str:
    sentences = split_sentences(text)
    if not sentences:
        return ""
    if len(sentences) <= 2:
        return " ".join(sentences)

    embeddings = _model.encode(sentences, normalize_embeddings=True)
    similarity_matrix = np.matmul(embeddings, embeddings.T)
    np.fill_diagonal(similarity_matrix, 0.0)

    sentence_scores = similarity_matrix.sum(axis=1)

    keep_count = max(1, int(round(len(sentences) * ratio)))
    top_indices = np.argsort(sentence_scores)[-keep_count:]
    top_indices = sorted(top_indices.tolist())

    summary_sentences = [sentences[idx] for idx in top_indices]
    return " ".join(summary_sentences)
