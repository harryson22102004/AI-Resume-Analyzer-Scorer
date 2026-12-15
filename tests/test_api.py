from fastapi.testclient import TestClient
from main import app
client=TestClient(app)
def test_health():
    assert client.get("/health").json()=={"status":"ok"}
def test_analyze_text_upload():
    r=client.post("/api/v1/analyze",data={"job_description":"Python FastAPI SQL"},files={"resume":("resume.txt",b"Python and FastAPI","text/plain")})
    assert r.status_code==200
    assert "ats_score" in r.json()
