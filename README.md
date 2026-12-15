# AI Resume Analyzer & ATS Scorer

A small FastAPI service that extracts text from PDF, DOCX, and TXT resumes and compares detected skills with a supplied job description.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Open `/docs` for the API. Health check: `GET /health`. Analysis: `POST /api/v1/analyze` with multipart fields `resume` and `job_description`.

## Scoring

The score is a transparent heuristic based on supported skill aliases and lexical overlap. It is not a proprietary ATS score and does not guarantee an interview or hiring outcome. Extend `SKILL_ALIASES` with domain-specific vocabulary as needed.

## Tests

```bash
pytest -q
```
