from app.embedder import get_embedding
from app.generator import generate_answer

def chunk_text(text, size=500, overlap=50):
    chunks, i = [], 0
    while i < len(text):
        chunks.append(text[i:i+size])
        i += size - overlap
    return chunks

def format_context(results):
    return "\n\n".join([
        f"Title: {r['metadata']['title']}\nSection: {r['metadata']['section']}\n{r['content']}"
        for r in results
    ])

def rag_query(store, query):
    emb = get_embedding(query)
    results = store.search(emb)
    context = format_context(results)
    return generate_answer(context, query)
