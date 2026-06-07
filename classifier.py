import json
import ollama
from models import ClassifyRequest, ClassifyResponse, Classification

MODEL = "qwen2.5:14b"
CONFIDENCE_THRESHOLD = 0.6

_client = ollama.AsyncClient()


async def _classify_open(note: str) -> ClassifyResponse:
    response = await _client.chat(
        model=MODEL,
        format="json",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a note classifier. Return ONLY valid JSON with no other text.\n"
                    'Format: {"classifications": [{"name": "Category", "confidence": 0.87}]}\n'
                    "Return exactly one classification (the best fit). "
                    "Confidence is a float between 0.0 and 1.0."
                ),
            },
            {"role": "user", "content": f"Classify this note:\n\n{note}"},
        ],
    )
    data = json.loads(response.message.content)
    return ClassifyResponse(
        classifications=[Classification(**c) for c in data["classifications"]]
    )


async def _classify_constrained(note: str, existing: list[str]) -> ClassifyResponse:
    categories = ", ".join(existing)
    response = await _client.chat(
        model=MODEL,
        format="json",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a note classifier. Return ONLY valid JSON with no other text.\n"
                    'Format: {"classifications": [{"name": "Category", "confidence": 0.87}]}\n'
                    "Return exactly one classification chosen from the provided list only. "
                    "Confidence is a float between 0.0 and 1.0."
                ),
            },
            {
                "role": "user",
                "content": (
                    f"Classify this note using only these categories: {categories}\n\n"
                    f"Note: {note}"
                ),
            },
        ],
    )
    data = json.loads(response.message.content)
    return ClassifyResponse(
        classifications=[Classification(**c) for c in data["classifications"]]
    )


async def classify(request: ClassifyRequest) -> ClassifyResponse:
    if not request.existing_classifications:
        return await _classify_open(request.note)

    if request.match_existing:
        return await _classify_constrained(request.note, request.existing_classifications)

    # composite: try constrained first, fall back to open if below threshold
    result = await _classify_constrained(request.note, request.existing_classifications)
    if result.classifications[0].confidence >= CONFIDENCE_THRESHOLD:
        return result
    return await _classify_open(request.note)
