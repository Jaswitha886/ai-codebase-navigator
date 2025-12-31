def parse_c(code: str) -> dict:
    functions = []
    for line in code.splitlines():
        if "(" in line and ")" in line and "{" in line:
            functions.append(line.strip())
    return {"functions": functions}
