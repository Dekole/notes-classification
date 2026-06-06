# notes-classification

## Purpose

Take unstructured notes as input and suggest classifications. Optionally accepts existing classifications to refine suggestions, including subclassifications.

## Inputs

- Unstructured note text
- *(V2+)* Existing classifications as a list

## Outputs

- Top-ranked classification with confidence score
- *(V2+)* Alternate classifications with confidence scores
- *(V3+)* Subclassifications using `Parent\\Child` notation

---

## Roadmap

### V1
- API service
- Input: unstructured note
- Output: single top-ranked classification with confidence score

### V2
- Add `existing_classifications` as input
- Add alternate classifications to output
- Classification names must be clean, no date-appended strings (e.g. no `Grocery/4/5/2026`)

### V3
- Add subclassifications using `Parent\\Child` notation

### VFuture
- Runtime system training as system scans note database periodically


---
## API Contract

### V1

**Input**
```json
{
  "note": "This is a note with unstructured data, and potentially carriage returns."
}
```

**Output**
```json
{
  "classifications": [
    {"name": "Work", "confidence": 0.87}
  ]
}
```

---

### V2

**Input**
```json
{
  "note": "This is a note with unstructured data, and potentially carriage returns.",
  "existing_classifications": ["Unclassified", "Journal", "Learn", "Work", "Grocery"]
}
```

**Output**
```json
{
  "classifications": [
    {"name": "Work", "confidence": 0.87},
    {"name": "Learn", "confidence": 0.61},
    {"name": "Unclassified", "confidence": 0.34}
  ]
}
```

---

### V3

**Input**
```json
{
  "note": "This is a note with unstructured data, and potentially carriage returns.",
  "existing_classifications": ["Unclassified", "Journal", "Learn", "Work", "Grocery"]
}
```

**Output**
```json
{
  "classifications": [
    {"name": "Work", "confidence": 0.87},
    {"name": "Work\\Meeting Notes", "confidence": 0.72},
    {"name": "Learn", "confidence": 0.61},
    {"name": "Unclassified", "confidence": 0.34}
  ]
}
```

> Note: confidence scores are model-estimated, not statistically calibrated.
> Subclassifications use backslash notation: `Parent\\Child`.
> Alternate classifications will not include date-appended or compound strings (e.g. `Grocery/4/5/2026`).

