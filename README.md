# Enterprise HR AI Assistant

A Streamlit-based HR assistant that uses a FastAPI backend and a retrieval-augmented generation workflow to answer HR policy questions from company documents.

## Overview

This project includes:

- `streamlit_app.py` — front-end UI for asking HR questions and uploading PDFs
- `api/main.py` — FastAPI backend that routes chat requests to the agent
- `agent/hr_agent.py` — HR agent that queries embeddings and calls OpenAI
- `rag/` — RAG utilities for chunking, embeddings, retrieval, and vector store management
- `documents/` — directory for source HR PDF files
- `vectordb/` — local Chroma vector store data

## Features

- Teal-themed, accessible Streamlit UI
- HR question answering powered by OpenAI and document retrieval
- PDF ingestion via `rag/ingest.py`
- ChromaDB persistent vector store for document search

## Prerequisites

- Python 3.11+ (recommended)
- `pip` package manager
- An OpenAI API key

## Setup

1. Create and activate a Python virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Install required packages:

```bash
pip install streamlit requests fastapi uvicorn python-dotenv openai chromadb sentence-transformers pypdf
```

3. Create a `.env` file in the project root with your OpenAI key:

```bash
OPENAI_API_KEY=your_openai_api_key_here
```

> Do not commit your `.env` file or your API key to source control.

## Running the project

### Start the backend

Run the FastAPI backend on port `8000`:

```bash
uvicorn api.main:app --reload --host 127.0.0.1 --port 8000
```

### Start the UI

In another terminal, run the Streamlit app:

```bash
streamlit run streamlit_app.py
```

### Access the app

Open your browser at:

```text
http://localhost:8501
```

## Document ingestion

The project can ingest PDF documents from the `documents/` folder using the RAG ingestion script.

```bash
python rag/ingest.py
```

This will:

- read PDFs from `documents/`
- chunk document content
- compute embeddings with SentenceTransformers
- store vectors in `vectordb/`

## File structure

- `streamlit_app.py` — Streamlit UI and custom CSS
- `api/main.py` — FastAPI server with `/chat` endpoint
- `agent/hr_agent.py` — OpenAI chat integration and retrieval logic
- `agent/prompt.py` — system prompt for the HR assistant
- `rag/chunker.py` — document chunker
- `rag/embeddings.py` — sentence transformer embedding model
- `rag/retrieve.py` — retrieval wrapper
- `rag/vector_store.py` — ChromaDB persistent store
- `rag/ingest.py` — PDF ingestion pipeline
- `documents/` — source HR PDFs
- `vectordb/` — local ChromaDB data

## Notes

- The UI currently uses a hardcoded upload form that posts to `http://127.0.0.1:8000/upload`. The backend in `api/main.py` currently only exposes `/chat`, so upload support may require additional API implementation.
- The agent uses `gpt-5-mini`; ensure your OpenAI account has access to the model.
- If you make changes to document content, re-run `python rag/ingest.py` to refresh the embeddings.

## Troubleshooting

- If the app cannot connect to `127.0.0.1:8000`, verify the backend is running.
- If the OpenAI request fails, confirm `OPENAI_API_KEY` is set and valid.
- If embeddings fail to load, ensure `sentence-transformers` is installed and that your environment supports PyTorch or TensorFlow.

## License

Use this repository for your internal HR assistant development and customize it for your enterprise needs.
