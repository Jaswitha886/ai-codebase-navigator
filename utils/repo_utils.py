import os
from config import IGNORED_DIRS

def is_valid_repo(path: str) -> bool:
    return os.path.exists(path) and os.path.isdir(path)

def count_files(path: str) -> int:
    count = 0
    for root, dirs, files in os.walk(path):
        dirs[:] = [d for d in dirs if d not in IGNORED_DIRS]
        count += len(files)
    return count
