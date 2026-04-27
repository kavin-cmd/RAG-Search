# 🧠 RAG-Based Semantic Search System  
### Production-Ready Retrieval-Augmented Generation Pipeline

---

## 🚀 Overview

This project implements a **scalable Retrieval-Augmented Generation (RAG) system** for intelligent, context-aware question answering over large datasets.

It combines:

- **Semantic Search (FAISS)**
- **High-quality Embeddings (OpenAI)**
- **Context-grounded LLM Generation**

to produce **accurate, non-hallucinated responses**.

---

## 🏗️ Architecture


User Query
↓
Embedding (OpenAI)
↓
Vector Search (FAISS)
↓
Top-K Relevant Chunks
↓
Context Injection
↓
LLM (GPT)
↓
Final Answer

---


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

---

## ⚙️ Tech Stack

- **Language**: Python  
- **Embeddings**: `text-embedding-3-small`  
- **LLM**: `gpt-4.1`  
- **Vector Database**: FAISS  
- **API Framework**: FastAPI  

---

## 🧩 How It Works

### 1. Data Ingestion
- Loads Wikipedia dataset (SQLite)
- Cleans and filters text
- Splits into chunks
- Generates embeddings

### 2. Vector Storage
- Stores embeddings in FAISS
- Stores metadata (title, section)

### 3. Query Pipeline
- Query → embedding
- Retrieve top-k chunks
- Build context
- Generate answer using LLM

---

💬 Example Query
What is quantum computing?

🧠 Example Output
Quantum computing is a type of computation that uses quantum-mechanical phenomena such as superposition and entanglement...

---

Key Features

✅ Context-grounded responses

✅ Metadata-aware retrieval

✅ Scalable vector search

✅ Modular architecture

✅ Production-ready pipeline

---

Limitations

No reranking (yet)

No hybrid search

Dependent on dataset quality

No real-time data

---

Future Improvements

Reranking (Cohere / cross-encoder)

Hybrid search (BM25 + vector)

Streaming responses

Frontend UI

Multi-dataset support

---

Use Cases

Knowledge assistants

Document Q&A

Research copilots

Internal company knowledge systems

---

Project Positioning

This project demonstrates:

Applied LLM engineering

Semantic search systems

End-to-end AI pipeline design
