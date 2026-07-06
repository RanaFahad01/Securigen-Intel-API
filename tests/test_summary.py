from fastapi.testclient import TestClient

from app.main import app


def test_summary_matches_manual_totals():
    with TestClient(app) as client:
        response = client.get("/api/v1/summary")

    assert response.status_code == 200
    body = response.json()
    assert body["total_attacks"] == 19557
    assert body["handled_count"] + body["unhandled_count"] == body["total_attacks"]
    assert body["coverage_ratio"] == round(body["handled_count"] / body["total_attacks"], 3)
    assert body["cve_ids"] == ["CVE-2022-22965", "CVE-2022-22963"]


def test_summary_filtered_by_country_is_smaller_and_consistent():
    with TestClient(app) as client:
        response = client.get("/api/v1/summary?country=Netherlands")

    assert response.status_code == 200
    body = response.json()
    assert 0 < body["total_attacks"] < 19557
    assert body["unique_countries"] == 1
    assert body["top_country"] == "Netherlands"


def test_summary_with_no_matches_returns_zeroed_response():
    with TestClient(app) as client:
        response = client.get("/api/v1/summary?country=Atlantis")

    assert response.status_code == 200
    body = response.json()
    assert body["total_attacks"] == 0
    assert body["coverage_ratio"] == 0.0
    assert body["top_country"] is None
    assert body["date_range"] == {"from": None, "to": None}
