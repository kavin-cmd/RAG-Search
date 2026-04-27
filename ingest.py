import sqlite3, faiss, pickle
from app.embedder import get_embedding
from app.retriever import VectorStore
from app.rag_pipeline import chunk_text

conn = sqlite3.connect("data/enwiki-20170820.db")
cur = conn.cursor()

cur.execute("SELECT Title, Section_Title, Section_Text FROM wikipedia")
rows = cur.fetchall()

def clean(t): return t.replace("\n"," ").strip()

docs, embs = [], []

for i,(title,sec,text) in enumerate(rows[:30000]):
    if not text or len(text)<200: continue
    for chunk in chunk_text(clean(text)):
        emb = get_embedding(chunk)
        embs.append(emb)
        docs.append({
            "content": chunk,
            "metadata": {"title": title, "section": sec}
        })
    if i%500==0: print("Processed",i)

store = VectorStore(dim=len(embs[0]))
store.add(embs, docs)

faiss.write_index(store.index,"vector_store/faiss.index")
pickle.dump(store.documents, open("vector_store/docs.pkl","wb"))

print("Done")
