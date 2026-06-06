# notes-classification

Purpose:
- Take unstructured notes as input and suggests classification for the notes
- <Stretch> Takes existing classifications to help refine the classifications - which can include subclassification

Inputs:
- Unstructured notes
- Existing classifications as comma-separated list
- Example:
-- Unstructured notes:
--- "This is a note with unstructured data, and potentially carriage returns."
-- Existing classifications
--- "Unclassified, Journal, Learn, Work, Grocery"


Outputs:
- The top-ranked classification
-- Other potential classifications
-- Example
--- Classification: "Notes"
--- Alternates: "Unclassified, Work"


*Roadmap*:

V1
- API service 
- Input of unstructured note, with output of classification


V2
- Add input of existing classification
- Add output of altenate classifications. No (e.g. no Grocery/4/5/2026)

V3:
- Add subclassifications

VFuture
- Run-time System training as system scans note database periodically

