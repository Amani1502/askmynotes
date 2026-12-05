"""Web server for AskMyNotes."""
import requests
from flask import Flask, jsonify, render_template, request

import rag

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 20 * 1024 * 1024  # 20 MB

# The current document lives in memory; upload again after a restart.
document = {"chunks": None, "vectors": None}

OLLAMA_HELP = "Cannot get a reply from Ollama. Check it is running and both models are pulled."


@app.get("/")
def home():
    return render_template("index.html")


@app.post("/upload")
def upload():
    file = request.files.get("pdf")
    if not file or not file.filename.lower().endswith(".pdf"):
        return jsonify(error="Please choose a PDF file."), 400
    try:
        chunks = rag.read_chunks(file.stream)
    except Exception:
        return jsonify(error="Could not read this PDF."), 400
    if not chunks:
        return jsonify(error="No text found. Scanned PDFs are not supported yet."), 400
    try:
        vectors = rag.build_index(chunks)
    except requests.RequestException:
        return jsonify(error=OLLAMA_HELP), 502
    document.update(chunks=chunks, vectors=vectors)
    return jsonify(pages=len({c["page"] for c in chunks}), chunks=len(chunks))


@app.post("/ask")
def ask():
    question = str((request.get_json(silent=True) or {}).get("question", "")).strip()
    if document["chunks"] is None:
        return jsonify(error="Upload a PDF first."), 400
    if not question:
        return jsonify(error="Type a question."), 400
    try:
        return jsonify(rag.answer(question, document["chunks"], document["vectors"]))
    except requests.RequestException:
        return jsonify(error=OLLAMA_HELP), 502


@app.errorhandler(413)
def too_big(_):
    return jsonify(error="PDF is larger than 20 MB."), 413


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
