import re

SKILL_ALIASES = {
    "python": ["python"], "java": ["java"], "javascript": ["javascript", "js"],
    "typescript": ["typescript"], "sql": ["sql"], "postgresql": ["postgresql", "postgres"],
    "machine learning": ["machine learning", "ml"], "deep learning": ["deep learning"],
    "nlp": ["nlp", "natural language processing"], "fastapi": ["fastapi"],
    "django": ["django"], "flask": ["flask"], "docker": ["docker"],
    "kubernetes": ["kubernetes", "k8s"], "aws": ["aws", "amazon web services"],
    "azure": ["azure"], "gcp": ["gcp", "google cloud"], "pytorch": ["pytorch"],
    "tensorflow": ["tensorflow"], "react": ["react"], "node.js": ["node.js", "nodejs"],
    "git": ["git"], "rest api": ["rest api", "restful api"], "llm": ["llm", "large language model"],
    "rag": ["rag", "retrieval augmented generation"], "langchain": ["langchain"],
}

def _terms(text: str) -> set[str]:
    return {re.sub(r"[^a-z0-9+#.]","", part.lower()) for part in re.findall(r"[A-Za-z][A-Za-z0-9+#.\-]*", text)}

def score_resume(resume: str, job_description: str) -> dict:
    jd = job_description.lower()
    found, missing = [], []
    for skill, aliases in SKILL_ALIASES.items():
        if any(alias in jd for alias in aliases):
            (found if any(alias in resume.lower() for alias in aliases) else missing).append(skill)
    coverage = round(100 * len(found) / max(1, len(found) + len(missing)))
    resume_words, jd_words = _terms(resume), _terms(job_description)
    overlap = len(resume_words & jd_words) / max(1, len(jd_words))
    overall = min(100, round(0.7 * coverage + 30 * overlap))
    return {
        "overall_score": overall, "ats_score": coverage,
        "skills_found": found, "skills_missing": missing,
        "skill_matches": [{"skill": s, "found": True} for s in found] +
                         [{"skill": s, "found": False} for s in missing],
        "suggestions": [f"Add truthful evidence for: {s}" for s in missing[:8]],
        "summary": "Deterministic keyword and overlap estimate; not a commercial ATS prediction.",
        "disclaimer": "Scores are heuristic estimates and do not guarantee screening outcomes."
    }
