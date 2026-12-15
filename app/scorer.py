import re
SKILL_ALIASES = {
"python":["python"],"java":["java"],"javascript":["javascript","js"],"typescript":["typescript"],"sql":["sql"],"postgresql":["postgresql","postgres"],"machine learning":["machine learning","ml"],"deep learning":["deep learning"],"nlp":["nlp","natural language processing"],"fastapi":["fastapi"],"django":["django"],"flask":["flask"],"docker":["docker"],"kubernetes":["kubernetes","k8s"],"aws":["aws","amazon web services"],"azure":["azure"],"gcp":["gcp","google cloud"],"pytorch":["pytorch"],"tensorflow":["tensorflow"],"react":["react"],"node.js":["node.js","nodejs"],"git":["git"],"rest api":["rest api","restful api"],"llm":["llm","large language model"],"rag":["rag","retrieval augmented generation"],"langchain":["langchain"]}
def _terms(text):
    return {x.lower() for x in re.findall(r"[A-Za-z][A-Za-z0-9+#.\-]*", text)}
def score_resume(resume, job_description):
    jd=job_description.lower()
    found,missing=[],[]
    for skill,aliases in SKILL_ALIASES.items():
        if any(a in jd for a in aliases):
            (found if any(a in resume.lower() for a in aliases) else missing).append(skill)
    coverage=round(100*len(found)/max(1,len(found)+len(missing)))
    overlap=len(_terms(resume)&_terms(job_description))/max(1,len(_terms(job_description)))
    return {"overall_score":min(100,round(.7*coverage+30*overlap)),"ats_score":coverage,"skills_found":found,"skills_missing":missing,"skill_matches":[{"skill":s,"found":True} for s in found]+[{"skill":s,"found":False} for s in missing],"suggestions":[f"Add truthful evidence for: {s}" for s in missing[:8]],"summary":"Deterministic keyword and overlap estimate; not a commercial ATS prediction.","disclaimer":"Heuristic estimate only; no screening outcome is guaranteed."}
