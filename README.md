# PeopleOps AI

PeopleOps AI is a small internal HR knowledge assistant for answering policy questions without digging through several PDFs. Upload company documents, ask a question in the Streamlit workspace, and get an answer grounded in the relevant policy text with the source documents shown alongside it.

It is intended as a focused RAG project: the UI stays simple, the API owns the retrieval and model call, and the local Chroma database keeps the indexed policy chunks between runs.

## What it can do

- Answer questions about leave, benefits, attendance, travel, remote work, and other indexed policies.
- Show the documents used for each answer.
- Upload a PDF from the UI and index it immediately.
- Replace old chunks when a document with the same name is uploaded again.
- Keep a local conversation during the current Streamlit session.
- Switch between a polished dark workspace and a light appearance.

## How it works

```text
Streamlit UI
    │
    ├── GET /documents
    ├── POST /upload
    └── POST /chat
             │
             ▼
      FastAPI + HR agent
             │
             ├── SentenceTransformer embeddings
             ├── ChromaDB similarity search
             └── OpenAI response using retrieved policy context
```

The assistant is instructed to answer only from the retrieved HR context. If nothing relevant is found, it returns a clear fallback instead of guessing.

## Project structure

```text
HR_AI_Agent/
├── api/
│   └── main.py                 # FastAPI routes for chat, uploads, and documents
├── agent/
│   ├── hr_agent.py             # Retrieval + OpenAI answer generation
│   └── prompt.py               # Grounding instructions for the model
├── documents/                  # Source HR policy PDFs
├── memory/                     # Conversation-memory experiment utilities
├── mcp/                        # MCP server experiments
├── prompts/                    # Additional prompt modules
├── rag/
│   ├── chunker.py              # PDF text chunking
│   ├── embeddings.py           # all-MiniLM-L6-v2 embedding wrapper
│   ├── ingest.py               # PDF extraction and indexing
│   ├── retrieve.py             # Similarity-search wrapper
│   └── vector_store.py         # Persistent ChromaDB collection
├── streamlit_app/
│   ├── config.toml             # Streamlit defaults
│   └── streamlit_app.py        # PeopleOps AI workspace
├── tools/                      # Standalone HR utility experiments
├── vectordb/                   # Local ChromaDB data (generated/persisted)
├── requirements.txt
└── README.md
```

## Run it locally

### 1. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### 2. Add your OpenAI key

Create a `.env` file in the project root:

```bash
OPENAI_API_KEY=your_key_here
```

Keep this file private. It is already ignored by Git.

### 3. Start the API

```bash
uvicorn api.main:app --reload --host 127.0.0.1 --port 8000
```

### 4. Start the Streamlit app

In a second terminal:

```bash
streamlit run streamlit_app/streamlit_app.py
```

Open http://localhost:8501.

If port `8000` is busy, choose another backend port and point the UI to it:

```bash
HR_API_URL=http://127.0.0.1:8010 streamlit run streamlit_app/streamlit_app.py
```

## Adding documents

You can upload a PDF from the sidebar, or place PDFs in `documents/` and run:

```bash
python rag/ingest.py
```

Only selectable PDF text is currently supported. Scanned PDFs need OCR before they can be indexed.

## Notes for development

- The app uses `gpt-5-mini`; your OpenAI project must have access to that model.
- The vector store is local, so move `vectordb/` to durable storage before deploying it as a shared service.
- The `test_*.py` scripts are small manual checks for the retriever, embeddings, tools, planner, and memory helpers.
- This is an internal knowledge assistant, not a replacement for HR review of sensitive or policy-changing decisions.

## License

Use and adapt this project for internal HR knowledge workflows.
