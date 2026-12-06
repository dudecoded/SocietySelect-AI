# ML modules

This folder contains the machine-learning and NLP components used by SocietySelect AI.

## Implemented NLP baseline

The current API integration reuses the approach developed in the Kaggle notebooks:

1. **Resume parsing (Notebook 01):** PyMuPDF extracts selectable text from each PDF page, followed by minimal whitespace cleanup. Scanned/image-only PDFs are reported as unreadable; OCR is not implemented.
2. **Skill extraction (Notebook 02):** a version-controlled phrase/alias dictionary detects canonical skills. This is a transparent dictionary baseline, not a trained NER model.
3. **Skill matching (Notebooks 03 and 05):** canonicalized exact overlap is the active API baseline. Society requirements are illustrative and must be confirmed by mentors.
4. **Recommendation:** candidates are ranked within each society by match percentage, exact match count, then student ID for deterministic tie-breaking.

## Semantic matching status

Sentence Transformer experiments from Notebooks 04–06 remain research/evaluation work. The latest hybrid Notebook 05 run at its experimental 0.72 threshold produced zero semantic match pairs and no change from the exact baseline in the evaluated 100 student-society comparisons. Therefore semantic matching is not enabled in the API baseline. The manual review threshold analysis is preliminary and is not sufficient to claim a validated semantic model or a generally optimal threshold.

## API

Start the API from the `backend/` directory:

```powershell
uvicorn app.main:app --reload
```

Interactive API documentation is available at `/docs`. See [the ML API contract](../../docs/ml-api-contract.md).

## Scoring limitations

The current recommendation score uses skill overlap only. Exam, interview, and probation-project scores are not included because validated assessment inputs and agreed weights have not yet been integrated. Recommendations are decision-support signals; mentors retain final selection authority.

## Data policy

Do not commit real resumes or personal student data. Use synthetic examples or data with suitable licenses and consent. Keep local datasets outside Git and record the source and limitations of every dataset.
