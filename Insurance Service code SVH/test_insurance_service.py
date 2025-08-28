from fastapi.testclient import TestClient
from run import app

client = TestClient(app)

def test_health_smoke():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json().get("status") == "ok"


def test_plans_smoke():
    r = client.get("/insurance/plans")
    assert r.status_code == 200
    assert isinstance(r.json(), list)
