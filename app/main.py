from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from app.parser import extract_text
from app.scorer import score_resume
app=FastAPI(title="Resume Analyzer API",version="2.0.0")
@app.get("/health")
def health(): return {"status":"ok"}
@app.post("/api/v1/analyze")
async def analyze_resume(resume:UploadFile=File(...),job_description:str=Form(...)):
    if not job_description.strip(): raise HTTPException(422,"job_description is required")
    if not resume.filename: raise HTTPException(400,"A filename is required")
    content=await resume.read()
    if len(content)>5*1024*1024: raise HTTPException(413,"File too large (maximum 5 MB)")
    try: return score_resume(extract_text(content,resume.filename),job_description)
    except ValueError as exc: raise HTTPException(400,str(exc)) from exc
