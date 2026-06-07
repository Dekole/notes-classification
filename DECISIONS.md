# Design Decisions

## Single endpoint over versioned routes

A versioned route approach (`/v1/classify`, `/v2/classify`) is standard for public APIs with multiple independent consumers. This service has one consumer and follows a purely additive evolution — each version adds optional fields, never removes or renames them. A single `/classify` endpoint with optional parameters avoids duplication and is easier to reason about for a small internal service.

## Local LLM over cloud API

Using Ollama with Qwen2.5:14b keeps all note data on the local machine. Notes are personal and potentially sensitive; sending them to a cloud API introduces a data privacy dependency that isn't warranted for a personal tool. Local inference also eliminates per-call cost and network latency variance.

## Multiple prompts over a single prompt for composite classification

An alternative design would use one LLM prompt that says "pick from this list if it fits, otherwise invent a label." The problem is that this hands the fallback decision to the model, making the threshold implicit and non-tunable. The chosen approach uses two explicit prompts — constrained first, open as fallback — with the threshold as a named constant in Python. This makes the behavior predictable, testable at each layer independently, and easy to tune against real data.

## Confidence threshold as a system constant, not an API parameter

Exposing the threshold as an API parameter would allow callers to tune it per request, but this creates inconsistent behavior across calls and puts a technical concern in front of the caller. The threshold is a system-level quality setting that should be tuned once against a representative dataset and then held stable.
