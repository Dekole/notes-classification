from pydantic import BaseModel


class ClassifyRequest(BaseModel):
    note: str
    existing_classifications: list[str] | None = None
    match_existing: bool = False


class Classification(BaseModel):
    name: str
    confidence: float


class ClassifyResponse(BaseModel):
    classifications: list[Classification]
