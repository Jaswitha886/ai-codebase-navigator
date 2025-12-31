from agents.retriever_agent import retrieve_context
from agents.planner_agent import choose_prompt
from langchain_community.llms import Ollama

llm = Ollama(model="llama3.2:latest")

def explain(question: str, mode: str):
    context = retrieve_context(question)
    system_prompt = choose_prompt(mode)

    prompt = f"""
    {system_prompt}

Rules:
- Do not use markdown
- Do not use ** or bullet symbols
- Write in clean paragraphs
- Keep explanations structured but plain text

Context:
{context}

Question:
{question}
"""


    return llm.invoke(prompt)
