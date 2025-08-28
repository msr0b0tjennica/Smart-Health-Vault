from fastapi.testclient import TestClient
from run import app

client = TestClient(app)

def test_user_list_smoke():
    response = client.get("/users/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)