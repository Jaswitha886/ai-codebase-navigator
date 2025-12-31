# AI Codebase Navigator & Explainer

An AI-powered system that can **ingest an entire codebase and explain it intelligently** using **Retrieval Augmented Generation (RAG)** and **agent-based reasoning**.

This project is designed to help developers, students, and reviewers quickly understand unfamiliar repositories without manually reading every file.

---

## 🚀 Features

- Ingest and index complete codebases
- Semantic search over source code using vector embeddings
- Accurate explanations grounded in retrieved code (RAG)
- Multiple explanation modes:
  - Mentor
  - Beginner
  - Interview
  - README-style summary
- Clean web-based UI for indexing and querying
- Runs fully locally using Ollama (no API keys)

---

## 🧠 Architecture Overview

The system is divided into **two distinct phases**:

### 1. Ingestion Phase
- User provides a repository path
- Source files are collected and read
- Code is split into chunks
- Embeddings are generated for each chunk
- Vectors are stored in a FAISS vector database

This phase prepares the repository for semantic search and does **not** involve the language model.

---

### 2. Explanation Phase
- User asks a natural language question
- Relevant code chunks are retrieved using similarity search
- Retrieved context is injected into a prompt
- A local LLaMA model generates a grounded explanation

This ensures explanations are based on the actual codebase and not hallucinated.

---

## 🧩 Technology Stack

- **Backend**: FastAPI
- **LLM Runtime**: Ollama (LLaMA 3.2)
- **RAG Components**:
  - Sentence Transformers for embeddings
  - FAISS for vector storage and retrieval
- **Agents**:
  - Planner Agent
  - Retriever Agent
  - Explainer Agent
- **Frontend**: HTML, CSS, JavaScript


---

## ▶️ How to Run

### 1. Prerequisites
- Python 3.12+
- Ollama installed

Pull the model:
```bash
ollama pull llama3.2:latest
```

### 2. Setup Environment
```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -r requirements.txt
```

### 3. Start Ollama
```bash
ollama serve
```

### 4. Run Backend
```bash
uvicorn app:app --reload
```
Backend runs at: `http://127.0.0.1:8000`

### 5. Run Frontend
```bash 
cd frontend
python -m http.server 5500
```
Open: `http://127.0.0.1:5500`

## 🧪 Usage

### Step 1: Index a Repository

- Enter the local repository path  
- Click **Index Repository**  
- Wait for confirmation  

### Step 2: Ask Questions

Example questions:
- Explain app.py
- Describe the backend architecture
- How does RAG work in this project?
- Generate a README explanation

---

## ✅ Why This Project Matters

- Demonstrates real-world RAG usage
- Uses agent-based reasoning instead of monolithic prompts
- Runs fully offline
- Designed with clean separation of concerns
- Suitable for internships, demos, and technical reviews

## Conclusion

This project showcases a practical implementation of Retrieval Augmented Generation for understanding real-world codebases. By combining vector-based retrieval with agent-driven reasoning, the system produces accurate, grounded explanations while running entirely locally. It provides a strong foundation for building intelligent developer-assistance tools.
