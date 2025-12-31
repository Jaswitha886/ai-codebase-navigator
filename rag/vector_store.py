import os
from langchain_community.vectorstores import FAISS
from rag.embedder import get_embedder
from config import VECTOR_DIR

def save_vectors(texts, metadatas):
    embedder = get_embedder()
    db = FAISS.from_texts(texts, embedder, metadatas=metadatas)
    db.save_local(str(VECTOR_DIR))

def load_vectors():
    embedder = get_embedder()
    return FAISS.load_local(str(VECTOR_DIR), embedder, allow_dangerous_deserialization=True)
