import os
from config import IGNORED_DIRS, ALLOWED_EXTENSIONS

def collect_files(base_path: str):
    files = []

    for root, dirs, filenames in os.walk(base_path):
        dirs[:] = [d for d in dirs if d not in IGNORED_DIRS]

        for file in filenames:
            if any(file.endswith(ext) for ext in ALLOWED_EXTENSIONS):
                files.append(os.path.join(root, file))

    return files
