# notes-classification

A local API service that classifies unstructured notes using a locally-hosted LLM. No data leaves the machine.

## Purpose

Take unstructured note text as input and suggest a classification with a confidence score. Optionally accepts an existing list of classifications to match against, with a configurable fallback to open classification when no good match is found.

## Getting Started

**Prerequisites:** Python 3.12+, Ollama running with `qwen2.5:14b` pulled.

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/uvicorn main:app --reload
```

API is now live at `http://localhost:8000`. Interactive docs at `http://localhost:8000/docs`.

---

## API

### `POST /classify`

**Classify freely** — no existing categories, model picks its own label:
```bash
curl -X POST http://localhost:8000/classify \
  -H "Content-Type: application/json" \
  -d '{"note": "picked up milk and eggs on the way home"}'
```

**Composite match** *(default when list provided)* — tries to match existing categories, falls back to open classification if confidence is low:
```bash
curl -X POST http://localhost:8000/classify \
  -H "Content-Type: application/json" \
  -d '{
    "note": "picked up milk and eggs on the way home",
    "existing_classifications": ["Work", "Journal", "Grocery", "Learn"]
  }'
```

**Strict match** — must pick from existing list, no fallback:
```bash
curl -X POST http://localhost:8000/classify \
  -H "Content-Type: application/json" \
  -d '{
    "note": "picked up milk and eggs on the way home",
    "existing_classifications": ["Work", "Journal", "Grocery", "Learn"],
    "match_existing": true
  }'
```

**Response:**
```json
{
  "classifications": [
    {"name": "Grocery", "confidence": 0.95}
  ]
}
```

### Request fields

| Field | Type | Required | Description |
|---|---|---|---|
| `note` | string | Yes | Unstructured note text to classify |
| `existing_classifications` | list of strings | No | Known categories to match against |
| `match_existing` | boolean | No (default: `false`) | When `true`, constrains output to existing list only. When `false` (default), uses composite mode with open fallback. |

---

## Further Reading

- [Architecture](ARCHITECTURE.md) — system design and classification flow
- [Design Decisions](DECISIONS.md) — rationale behind key technical choices

---

## Roadmap

### Done
- Single `/classify` endpoint
- Open classification (no existing categories)
- Constrained classification (pick from existing list)
- Composite mode with confidence-based fallback

### Planned
- Subclassifications using `Parent\Child` notation
- Alternate classifications (multiple ranked results)
- Periodic retraining as the note database grows
