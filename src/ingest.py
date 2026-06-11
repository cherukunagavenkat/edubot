from src.config import CHUNK_OVERLAP, CHUNK_SIZE, KNOWLEDGE_DIR


def _chunk_text(text: str, source: str) -> list[dict]:
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
    chunks: list[dict] = []
    buffer = ""

    for para in paragraphs:
        if para.startswith("#"):
            continue
        if len(buffer) + len(para) + 2 <= CHUNK_SIZE:
            buffer = f"{buffer}\n\n{para}".strip() if buffer else para
        else:
            if buffer:
                chunks.append({"text": buffer, "source": source})
            buffer = para

    if buffer:
        chunks.append({"text": buffer, "source": source})

    final: list[dict] = []
    for item in chunks:
        text = item["text"]
        if len(text) <= CHUNK_SIZE:
            final.append(item)
            continue
        start = 0
        while start < len(text):
            end = min(start + CHUNK_SIZE, len(text))
            final.append({"text": text[start:end], "source": source})
            start = end - CHUNK_OVERLAP if end < len(text) else end

    return final


def load_documents() -> list[dict]:
    documents: list[dict] = []
    for path in sorted(KNOWLEDGE_DIR.glob("*.md")):
        raw = path.read_text(encoding="utf-8")
        documents.extend(_chunk_text(raw, source=path.stem))
    return documents
