# AskMyNotes

Ask questions about a PDF and see which pages the answer came from. Runs fully on your computer, no API key.

## How it works
1. The PDF is read page by page and split into overlapping chunks.
2. Each chunk becomes a vector (`nomic-embed-text` via Ollama).
3. Your question becomes a vector; the closest chunks are found by cosine similarity.
4. `llama3.2:3b` answers using only those chunks, or says "Not found in the document."

## Run
Install Python and [Ollama](https://ollama.com), then:

    ollama pull llama3.2:3b
    ollama pull nomic-embed-text
    pip install -r requirements.txt
    python app.py

Open http://127.0.0.1:5000

## Test accuracy
Write about 20 questions in `questions.json`, then:

    python eval.py yourfile.pdf questions.json

## Limitations
- Text PDFs only (no scanned pages)
- One document at a time, for one user, kept in memory
- The model can still make mistakes, so check the source pages
