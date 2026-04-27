# Top-Tier RAG Semantic Search System

## Features
- FAISS vector search
- OpenAI embeddings + LLM
- Metadata-aware retrieval
- Clean architecture
- Production-ready structure

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env
```

## Run Ingestion

```bash
python ingest.py
```

## Run API

```bash
uvicorn app.main:app --reload
```

## API Docs
http://127.0.0.1:8000/docs
