from utils.file_utils import collect_files
from parsers.file_loader import load_file
from rag.chunker import chunk_code
from rag.vector_store import save_vectors

def ingest_repository(path: str):
    texts = []
    metadatas = []

    files = collect_files(path)

    for file in files:
        content = load_file(file)
        chunks = chunk_code(content)

        for chunk in chunks:
            texts.append(chunk)
            metadatas.append({"source": file})

    save_vectors(texts, metadatas)
