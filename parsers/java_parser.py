def parse_java(code: str) -> dict:
    classes = []
    for line in code.splitlines():
        line = line.strip()
        if line.startswith("class "):
            classes.append(line.split()[1])
    return {"classes": classes}
