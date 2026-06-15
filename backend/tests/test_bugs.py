
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_bug():
    res = client.post("/bugs", json={
        "title": "Bug 1",
        "description": "desc",
        "severity": "High"
    })
    assert res.status_code == 201

def test_get_bugs():
    res = client.get("/bugs")
    assert res.status_code == 200
