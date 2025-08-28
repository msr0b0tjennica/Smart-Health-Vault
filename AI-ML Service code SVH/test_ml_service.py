from fastapi.testclient import TestClient
from run import app

client = TestClient(app)

def test_health_minimal():
    # smoke test one endpoint
    r = client.post("/ml/summarize", json={"text": "This is a demo text for summarization."})
    assert r.status_code == 200
    assert "summary" in r.json()
