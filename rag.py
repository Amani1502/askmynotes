"""Core logic: read a PDF, split it into chunks, find relevant chunks, ask the model."""
import os

import numpy as np
import requests
from pypdf import PdfReader

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
CHAT_MODEL = os.getenv("CHAT_MODEL", "llama3.2:3b")
EMBED_MODEL = os.getenv("EMBED_MODEL", "nomic-embed-text")
MIN_SCORE = float(os.getenv("MIN_SCORE", "0.35"))
NOT_FOUND = "Not found in the document."


def read_chunks(pdf_file, size=800, overlap=150):
    """Return [{'page': 1, 'text': '...'}]. A chunk never crosses a page."""
    chunks = []
    for page_no, page in enumerate(PdfReader(pdf_file).pages, start=1):
        text = " ".join((page.extract_text() or "").split())
        for start in range(0, len(text), size - overlap):
            chunks.append({"page": page_no, "text": text[start:start + size]})
            if start + size >= len(text):
                break
    return chunks


def embed(texts):
    """Turn texts into unit-length vectors using Ollama."""
    vectors = []
    for i in range(0, len(texts), 32):
        r = requests.post(f"{OLLAMA_URL}/api/embed",
                          json={"model": EMBED_MODEL, "input": texts[i:i + 32]},
                          timeout=300)
        r.raise_for_status()
        vectors.extend(r.json()["embeddings"])
    arr = np.array(vectors, dtype=float)
    return arr / np.maximum(np.linalg.norm(arr, axis=1, keepdims=True), 1e-12)


def build_index(chunks):
    return embed(["search_document: " + c["text"] for c in chunks])


def search(question, chunks, vectors, k=4):
    """Return the k chunks most similar to the question (cosine similarity)."""
    scores = vectors @ embed(["search_query: " + question])[0]
    best = np.argsort(scores)[::-1][:k]
    return [{**chunks[i], "score": round(float(scores[i]), 3)} for i in best]


def answer(question, chunks, vectors):
    hits = [h for h in search(question, chunks, vectors) if h["score"] >= MIN_SCORE]
    if not hits:
        return {"answer": NOT_FOUND, "sources": []}

    context = "\n\n".join(f"[Page {h['page']}] {h['text']}" for h in hits)
    system = ("Answer using only the context. Mention the page number like (page 2). "
              f"If the context does not contain the answer, reply exactly: {NOT_FOUND}")
    r = requests.post(f"{OLLAMA_URL}/api/chat", timeout=300, json={
        "model": CHAT_MODEL,
        "stream": False,
        "options": {"temperature": 0},
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"},
        ],
    })
    r.raise_for_status()
    text = r.json()["message"]["content"].strip()
    if NOT_FOUND.rstrip(".").lower() in text.lower():
        return {"answer": NOT_FOUND, "sources": []}
    return {"answer": text, "sources": hits}
