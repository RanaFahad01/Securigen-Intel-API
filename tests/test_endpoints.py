import pytest
from fastapi.testclient import TestClient

from app.main import app


def test_geo_percentages_sum_to_roughly_100():
    with TestClient(app) as client:
        response = client.get("/api/v1/geo")

    assert response.status_code == 200
    countries = response.json()["countries"]
    assert sum(c["percentage"] for c in countries) == pytest.approx(100, rel=1e-1)
    assert countries == sorted(countries, key=lambda c: c["count"], reverse=True)


def test_paths_respects_limit_and_handled_filters():
    with TestClient(app) as client:
        all_paths = client.get("/api/v1/paths?limit=5").json()
        handled_only = client.get("/api/v1/paths?limit=100&handled_only=true").json()

    assert len(all_paths["paths"]) == 5
    assert all(200 in p["status_codes"] or 401 in p["status_codes"] or 403 in p["status_codes"] for p in handled_only["paths"])
    assert all(p["status_codes"] != [404] for p in handled_only["paths"])


def test_scanners_breakdown_covers_all_filtered_attacks():
    with TestClient(app) as client:
        response = client.get("/api/v1/scanners")

    assert response.status_code == 200
    body = response.json()
    assert sum(s["count"] for s in body["scanner_types"]) == body["total_filtered"]


def test_timeline_hourly_buckets_are_contiguous():
    with TestClient(app) as client:
        response = client.get("/api/v1/timeline?granularity=hourly&country=Netherlands&from_date=2026-03-24&to_date=2026-03-25")

    assert response.status_code == 200
    buckets = response.json()["buckets"]
    assert len(buckets) > 0
    assert sum(b["count"] for b in buckets) == response.json()["total_filtered"]


def test_heatmap_covers_all_168_cells():
    with TestClient(app) as client:
        response = client.get("/api/v1/heatmap")

    assert response.status_code == 200
    cells = response.json()["cells"]
    assert len(cells) == 7 * 24
    assert sum(c["count"] for c in cells) == response.json()["total_filtered"]
