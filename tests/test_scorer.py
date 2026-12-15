from app.scorer import score_resume

def test_skill_match_and_missing_skill():
    result=score_resume("Python FastAPI PostgreSQL","Need Python, FastAPI, Docker and SQL")
    assert "python" in result["skills_found"]
    assert "fastapi" in result["skills_found"]
    assert "docker" in result["skills_missing"]
    assert 0<=result["ats_score"]<=100

def test_empty_job_description_is_safe():
    assert score_resume("Python","")["ats_score"]==0
