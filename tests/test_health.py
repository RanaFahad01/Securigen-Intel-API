from fastapi.testclient import TestClient

from app.main import app


def test_health_reports_loaded_attacks():
    with TestClient(app) as client:
        response = client.get("/api/v1/health")

    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "healthy"
    assert body["indexes_built"] is True
    assert body["attacks_loaded"] > 0
