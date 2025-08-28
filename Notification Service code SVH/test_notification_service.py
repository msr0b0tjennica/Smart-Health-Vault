from fastapi.testclient import TestClient
from run import app

client = TestClient(app)

def test_health_smoke():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json().get("status") == "ok"


def test_send_smoke():
    r = client.post("/notifications/send", json={
        "user_id": "u1",
        "title": "Hello",
        "message": "World",
        "type": "general",
        "channels": ["push"]
    })
    assert r.status_code == 200
    body = r.json()
    assert body.get("status") == "queued"
