from pydantic import BaseModel

class ExplainResponse(BaseModel):
    answer: str
