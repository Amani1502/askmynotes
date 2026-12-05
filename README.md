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


# AskMyNotes – AI-Powered PDF Question Answering

AskMyNotes is an AI-powered document question-answering application that allows users to upload PDF files and ask questions about their content. Instead of manually searching through lengthy documents, users can interact with their notes and receive relevant answers with source page references.

The application uses Retrieval-Augmented Generation (RAG), local language models, and semantic search to provide context-aware responses.

## 🚀 Features

- **PDF Upload:** Upload PDF documents and process their content.
- **AI-Powered Answers:** Ask questions and receive intelligent answers based on document content.
- **Retrieval-Augmented Generation (RAG):** Retrieves relevant document sections before generating responses.
- **Semantic Search:** Uses embeddings to identify contextually relevant information.
- **Source References:** Displays page references to help users locate the original information.
- **Local AI Processing:** Uses Ollama to run language models locally.
- **Error Handling:** Handles invalid uploads and processing errors.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Flask | Web application framework |
| Ollama | Local AI model execution |
| Llama 3.2 | Answer generation |
| Nomic Embed Text | Text embeddings |
| RAG | Document retrieval and question answering |
| HTML, CSS, JavaScript | User interface |

## 📂 Project Structure

```text
askmynotes/
│
├── app.py
├── rag.py
├── eval.py
├── requirements.txt
├── questions.json
│
├── templates/
│   └── index.html
│
├── static/
│   ├── css/
│   └── js/
│
├── uploads/
│
└── README.md
```

*Note: The folder structure above is illustrative. Adjust it to match your actual project files.*

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/askmynotes.git
cd askmynotes
```

### 2. Install Ollama

Download Ollama from:

https://ollama.com/download

### 3. Download the required models

```bash
ollama pull llama3.2:3b
ollama pull nomic-embed-text
```

### 4. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python app.py
```

### 6. Open in your browser

```text
http://127.0.0.1:5000
```

Upload a text-based PDF and start asking questions!

## 🧠 How It Works

1. User uploads a PDF document.
2. The application extracts text from the PDF.
3. Extracted content is divided into smaller chunks.
4. Nomic Embed Text converts chunks into vector embeddings.
5. Relevant chunks are retrieved using similarity search.
6. Llama 3.2 generates an answer using the retrieved context.
7. The application displays the answer along with source page references.

## 🎯 Use Cases

- Students can ask questions about study materials.
- Developers can search technical documentation.
- Professionals can explore lengthy PDF reports.
- Researchers can find information in academic papers.
- Anyone can interact with personal notes and documents.

## 🔮 Future Improvements

- Support for multiple PDF documents.
- Chat history and conversation management.
- Improved document retrieval and ranking.
- Support for scanned PDFs using OCR.
- Export answers and summaries.
- Improved evaluation and answer accuracy.

## 👨‍💻 Author

**Your Name**

GitHub: https://github.com/YOUR_USERNAME

## 📄 License

This project is licensed under the MIT License.

---

⭐ If you find this project interesting, consider giving it a star!
