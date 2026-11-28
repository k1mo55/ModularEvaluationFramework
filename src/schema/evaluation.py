from pydantic import BaseModel, Field


class Evidence(BaseModel):
    document_id: str
    page_number: int
    text: str


class EvaluationSample(BaseModel):
    query_id: str
    query: str
    evidence: list[Evidence]
    answer: str | None = None
    metadata: dict = Field(default_factory=dict)