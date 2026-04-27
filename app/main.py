from fastapi import FastAPI
import faiss, pickle

from app.retriever import VectorStore
from app.rag_pipeline import rag_query

app = FastAPI()

index = faiss.read_index("vector_store/faiss.index")
docs = pickle.load(open("vector_store/docs.pkl","rb"))

store = VectorStore(dim=index.d)
store.index = index
store.documents = docs

@app.get("/")
def root():
    return {"status":"running"}

@app.post("/query")
def query(q: str):
    return {"response": rag_query(store, q)}
