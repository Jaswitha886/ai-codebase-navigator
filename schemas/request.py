from pydantic import BaseModel

class IngestRequest(BaseModel):
    path: str

class ExplainRequest(BaseModel):
    question: str
    mode: str = "mentor"
