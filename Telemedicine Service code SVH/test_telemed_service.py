from fastapi.testclient import TestClient
from run import app

client = TestClient(app)

def test_telemed_appt_smoke():
    r = client.get("/telemed/appointments")
    assert r.status_code == 200
    assert isinstance(r.json(), list)
