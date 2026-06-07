from fastapi import FastAPI
from models import ClassifyRequest, ClassifyResponse
from classifier import classify

app = FastAPI(title="Notes Classifier")


@app.post("/classify", response_model=ClassifyResponse)
async def classify_note(request: ClassifyRequest) -> ClassifyResponse:
    return await classify(request)
