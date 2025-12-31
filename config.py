from pathlib import Path

BASE_DIR = Path(__file__).parent

DATA_DIR = BASE_DIR / "data"
VECTOR_DIR = DATA_DIR / "vector_store"

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
LLM_MODEL = "llama3.2:latest"

IGNORED_DIRS = {".git", ".venv", "node_modules", "__pycache__"}
ALLOWED_EXTENSIONS = {".py", ".js", ".java", ".c", ".cpp", ".md"}
