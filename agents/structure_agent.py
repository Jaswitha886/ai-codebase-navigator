import os
from config import IGNORED_DIRS

def analyze_structure(repo_path: str) -> dict:
    structure = {
        "folders": set(),
        "files": [],
        "languages": set()
    }

    for root, dirs, files in os.walk(repo_path):
        dirs[:] = [d for d in dirs if d not in IGNORED_DIRS]

        structure["folders"].add(os.path.relpath(root, repo_path))

        for file in files:
            structure["files"].append(file)
            ext = os.path.splitext(file)[1]
            if ext:
                structure["languages"].add(ext)

    structure["folders"] = list(structure["folders"])
    structure["languages"] = list(structure["languages"])

    return structure
