def choose_prompt(mode: str):
    if mode == "beginner":
        return "Explain this codebase step by step in simple terms."
    if mode == "interview":
        return "Explain this codebase as if in a technical interview."
    if mode == "readme":
        return "Summarize this codebase for a README file."
    return "Explain the architecture and flow clearly."
