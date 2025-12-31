def parse_code(text: str) -> dict:
    return {
        "lines": len(text.splitlines()),
        "characters": len(text)
    }
