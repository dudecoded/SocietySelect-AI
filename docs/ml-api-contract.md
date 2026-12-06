# SocietySelect AI — ML API contract

Base URL during local development: `http://127.0.0.1:8000`

## Health

`GET /health`

Returns `{"status":"healthy"}`.

## Process a resume

`POST /ml/process-resume` — multipart form data:

- `student_id`: student identifier supplied by the calling application.
- `file`: PDF resume (maximum 10 MB).

The response includes extracted skill names, the extraction method, and one exact-match score per configured society. The parser only extracts selectable PDF text; image-only/scanned PDFs need OCR in a future stage.

## Match skills

`POST /ml/match-skills` — JSON:

```json
{
  "student_skills": ["python", "pandas", "scikit-learn"],
  "society": "AI & Data Science Society"
}
```

Returns exact canonical skill matches, missing requirements, and a percentage.

## Recommend candidates

`POST /ml/recommend` — JSON:

```json
{
  "society": "AI & Data Science Society",
  "top_k": 10,
  "candidates": [
    {"student_id": "STU001", "skills": ["python", "pandas", "numpy"]},
    {"student_id": "STU002", "skills": ["python", "sql"]}
  ]
}
```

Returns a deterministic ranking for the requested society. The ranking currently uses exact skill overlap only. It does not include exam, interview, or project scores.

## Current model and data limitations

- Skill extraction is dictionary/phrase matching, not a trained NER model.
- Society requirements are illustrative and must be approved/maintained by mentors.
- Semantic matching is intentionally not active in the API baseline. The latest hybrid experiment did not add semantic matches at its tested threshold.
- No OCR, identity verification, or automated selection is implemented.
- Synthetic resume experiments are for pipeline prototyping and do not establish real-world recruitment accuracy.
- Human mentors retain final selection decisions.
