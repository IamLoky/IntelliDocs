# IntelliDocs – RAG-Powered Document Assistant

IntelliDocs is an AI-powered document assistant that allows users to upload PDF documents and ask questions about their contents using Retrieval-Augmented Generation (RAG).

Instead of relying solely on an LLM's pre-trained knowledge, IntelliDocs retrieves relevant passages from uploaded documents and uses them to generate context-aware answers with source references.


## Application Preview

![IntelliDocs Demo](frontend/public/intellidocs-demo.png)


## Features

- **PDF Ingestion:** Upload and extract text from PDF documents.
- **Text Chunking:** Split extracted content into smaller chunks for efficient retrieval.
- **Semantic Search:** Generate embeddings and retrieve relevant passages using ChromaDB.
- **Context-Aware Answers:** Use a locally hosted LLM through Ollama to answer questions based on retrieved context.
- **Source References:** Display supporting document excerpts and page references alongside answers.
- **Relevance Filtering:** Avoid generating answers when the retrieved context is insufficiently relevant.
- **Chat Interface:** Interactive React-based interface with Markdown-formatted responses.

## Tech Stack

| Component | Technology |
|---|---|
| Frontend | React, Vite, CSS |
| Backend | Python, FastAPI |
| Embeddings | Sentence Transformers (`all-MiniLM-L6-v2`) |
| Vector Database | ChromaDB |
| LLM Runtime | Ollama |
| PDF Processing | PyMuPDF |
| Metadata Storage | SQLite |

## Architecture

1. **Document Upload:** The user uploads a PDF through the React frontend.
2. **Text Extraction:** FastAPI receives the document and PyMuPDF extracts its text.
3. **Chunking:** Extracted text is divided into smaller chunks.
4. **Embedding Generation:** Sentence Transformers converts chunks into 384-dimensional embeddings.
5. **Vector Storage:** ChromaDB stores the embeddings and associated metadata.
6. **Retrieval:** A user query is embedded and compared against stored document vectors to retrieve relevant chunks.
7. **Answer Generation:** Retrieved context is passed to the locally hosted LLM through Ollama.
8. **Source Attribution:** The generated response includes references to the relevant document pages.

## Project Structure

```text
IntelliDocs/
├── backend/
│   ├── app/
│   │   ├── embeddings/
│   │   ├── generation/
│   │   ├── ingestion/
│   │   ├── retrieval/
│   │   ├── routes/
│   │   ├── database.py
│   │   ├── main.py
│   │   └── state.py
│   ├── requirements.txt
│   └── test_*.py
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── services/
│   │   ├── App.jsx
│   │   └── App.css
│   ├── package.json
│   └── vite.config.js
│
├── .gitignore
└── README.md
```

## Setup and Installation

### Prerequisites

- Python 3.11+
- Node.js and npm
- Ollama

### 1. Clone the repository

```bash
git clone https://github.com/IamLoky/IntelliDocs
cd IntelliDocs
```

### 2. Set up the backend

```bash
cd backend

python -m venv .venv
```

Activate the environment:

**Windows PowerShell:**
```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the backend:

```bash
python -m uvicorn app.main:app --reload
```

### 3. Set up Ollama

IntelliDocs uses Ollama to run the Qwen 2.5 0.5B language model locally.

1. Install [Ollama](https://ollama.com/).
2. Download the model:

```bash
ollama pull qwen2.5:0.5b
```

3. Ensure Ollama is running. The backend communicates with it through:

```text
http://localhost:11434/api/generate
```

The configured model is `qwen2.5:0.5b`.


### 4. Set up the frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Open the local URL displayed by Vite in your browser.

## How It Works

IntelliDocs follows a Retrieval-Augmented Generation pipeline:

```text
PDF Upload
    |
Text Extraction
    |
Text Chunking
    |
Embedding Generation
    |
ChromaDB Vector Storage
    |
User Query
    |
Semantic Retrieval
    |
Context + Query
    |
Local LLM (Ollama)
    |
Answer + Source References
```

## Future Improvements

- Support for additional document formats.
- Improved retrieval through hybrid search and reranking.
- Conversation memory and multi-turn contextual retrieval.
- Document-level access controls.
- Deployment with scalable model-serving infrastructure.

---

**IntelliDocs** – Making document understanding more interactive, searchable, and grounded in source material.
