# Architecture

## System Overview

A lightweight HTTP API that accepts unstructured note text and returns a classification with a confidence score. Classification is performed by a locally-hosted LLM (Qwen2.5:14b via Ollama) — no data leaves the machine.

## Components

```mermaid
graph LR
    Client["Client\n(curl / app)"]
    FastAPI["FastAPI\nmain.py"]
    Classifier["Classifier\nclassifier.py"]
    Ollama["Ollama\n(local server)"]
    Qwen["Qwen2.5:14b\n(local model)"]

    Client -->|"POST /classify"| FastAPI
    FastAPI --> Classifier
    Classifier -->|"chat API"| Ollama
    Ollama --> Qwen
```

- **FastAPI** — handles HTTP, validates request/response shapes via Pydantic models
- **Classifier** — contains all classification logic; isolated from the HTTP layer so prompt engineering changes never touch the route
- **Ollama** — local LLM server; exposes a chat API the classifier calls over localhost
- **Qwen2.5:14b** — the model that performs the actual classification

## Classification Flow

The classifier has three modes, selected automatically based on the request:

```mermaid
flowchart TD
    A[Incoming request] --> B{existing_classifications\nprovided?}
    B -->|No| C[Open call\ninvent freely]
    B -->|Yes| D{match_existing?}
    D -->|true| E[Constrained call\npick from list only]
    D -->|false - default| F[Constrained call\npick from list]
    F --> G{confidence\n>= threshold?}
    G -->|Yes| H[Return result]
    G -->|No| C
    C --> H
    E --> H
```

### Three paths

**Open call** — no existing classifications provided. The model invents a category label freely.

**Constrained call** (`match_existing: true`) — caller provides a list; model must pick from it. No fallback.

**Composite call** (`match_existing: false`, default) — tries constrained first. If the top result's confidence falls below the threshold, falls back to an open call. Balances consistency with existing categories against accuracy.

## Confidence Threshold

Defined as `CONFIDENCE_THRESHOLD = 0.6` in `classifier.py`. This is the tuning knob for composite behavior — raise it to prefer open classification more often, lower it to stick to existing categories more aggressively. Value is intentionally not an API parameter; it is a system-level setting tuned against real data.
