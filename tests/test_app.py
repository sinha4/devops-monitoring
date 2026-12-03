from app.main import app

def test_home():
    response = app.test_client().get("/")
    assert response.status_code == 200
    assert response.json["status"] == "running"

def test_health():
    response = app.test_client().get("/health")
    assert response.status_code == 200

def test_api():
    response = app.test_client().get("/api")
    assert response.status_code == 200

def test_metrics():
    response = app.test_client().get("/metrics")
    assert response.status_code == 200
