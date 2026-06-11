"""Offline TF-IDF search — no Hugging Face or SSL downloads required."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from src.config import INDEX_DIR, TOP_K
from src.ingest import load_documents

INDEX_FILE = INDEX_DIR / "search_index.joblib"
CHUNKS_FILE = INDEX_DIR / "chunks.json"


@dataclass
class SearchIndex:
    chunks: list[dict]
    vectorizer: TfidfVectorizer
    matrix: object

    def query(self, text: str, top_k: int = TOP_K) -> str:
        if not self.chunks:
            return ""
        query_vec = self.vectorizer.transform([text])
        scores = cosine_similarity(query_vec, self.matrix).flatten()
        ranked = scores.argsort()[::-1][:top_k]
        parts = []
        for i in ranked:
            if scores[i] <= 0:
                continue
            parts.append(self.chunks[i]["text"])
        return "\n\n".join(parts)


def build_index(force: bool = False) -> SearchIndex:
    INDEX_DIR.mkdir(parents=True, exist_ok=True)

    if not force and INDEX_FILE.exists() and CHUNKS_FILE.exists():
        return load_index()

    docs = load_documents()
    if not docs:
        raise FileNotFoundError("No lesson files in data/knowledge/")

    texts = [d["text"] for d in docs]
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    matrix = vectorizer.fit_transform(texts)

    index = SearchIndex(chunks=docs, vectorizer=vectorizer, matrix=matrix)
    joblib.dump(
        {"chunks": docs, "vectorizer": vectorizer, "matrix": matrix},
        INDEX_FILE,
    )
    CHUNKS_FILE.write_text(json.dumps(docs, indent=2), encoding="utf-8")
    return index


def load_index() -> SearchIndex:
    if not INDEX_FILE.exists():
        return build_index(force=False)
    data = joblib.load(INDEX_FILE)
    return SearchIndex(
        chunks=data["chunks"],
        vectorizer=data["vectorizer"],
        matrix=data["matrix"],
    )
