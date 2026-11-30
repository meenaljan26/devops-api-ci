from fastapi.testclient import TestClient
from app.main import app, get_redis

client = TestClient(app)

def setup_function():
    r = get_redis()
    r.delete("hits")

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_hits_increment_and_read():
    res1 = client.post("/hits")
    assert res1.status_code == 200
    assert res1.json() == {"hits": 1}

    res2 = client.post("/hits")
    assert res2.json() == {"hits": 2}

    res3 = client.get("/hits")
    assert res3.status_code == 200
    assert res3.json() == {"hits": 2}
