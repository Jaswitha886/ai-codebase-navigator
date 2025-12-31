from rag.vector_store import load_vectors

def retrieve_context(query: str):
    db = load_vectors()
    docs = db.similarity_search(query, k=4)
    return "\n".join(d.page_content for d in docs)
