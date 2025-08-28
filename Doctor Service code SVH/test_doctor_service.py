from fastapi.testclient import TestClient
from run import app

client = TestClient(app)

def test_doctor_list_smoke():
    r = client.get("/doctors")
    assert r.status_code == 200
    assert isinstance(r.json(), list)
