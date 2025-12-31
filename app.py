from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from schemas.request import IngestRequest, ExplainRequest
from services.ingestion_service import ingest_repository
from services.explanation_service import explain_codebase

app = FastAPI(title="AI Codebase Navigator")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/ingest")
def ingest_repo(req: IngestRequest):
    ingest_repository(req.path)
    return {"status": "Repository indexed successfully"}

@app.post("/explain")
def explain(req: ExplainRequest):
    return explain_codebase(req.question, req.mode)
