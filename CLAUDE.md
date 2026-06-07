# Notes Classifier — Dev Setup

## Environment

Python venv lives at `.venv/` in the project root. It is not committed to git.

If `.venv/` is missing (fresh clone or deleted), recreate it:
```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

## Running the server

```bash
.venv/bin/uvicorn main:app --reload
```

Swagger UI available at http://localhost:8000/docs

## LLM

Ollama must be running locally. Model: `qwen2.5:14b`

Check with: `ollama list`

## Project layout

- `main.py` — FastAPI app and route definitions
- `models.py` — Pydantic request/response shapes (API contract)
- `classifier.py` — classification logic (stub → Ollama)
- `requirements.txt` — Python dependencies
