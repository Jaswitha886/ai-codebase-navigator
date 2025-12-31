from agents.explainer_agent import explain

def explain_codebase(question: str, mode: str):
    answer = explain(question, mode)
    return {"answer": answer}
