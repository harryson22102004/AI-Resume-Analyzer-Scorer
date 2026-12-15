from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from app.parser import extract_text
from app.scorer import score_resume

app = FastAPI(title="Resume Analyzer API", version="2.0.0")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/api/v1/analyze")
async def analyze_resume(resume: UploadFile = File(...), job_description: str = Form(...)):
    if not job_description.strip():
        raise HTTPException(status_code=422, detail="job_description is required")
    if resume.filename is None:
        raise HTTPException(status_code=400, detail="A filename is required")
    content = await resume.read()
    if len(content) > 5 * 1024 * 1024:
        raise HTTPException(status_code=413, detail="File too large (maximum 5 MB)")
    try:
        text = extract_text(content, resume.filename)
        return score_resume(text, job_description)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
