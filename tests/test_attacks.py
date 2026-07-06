from fastapi.testclient import TestClient

from app.main import app


def test_default_pagination_shape():
    with TestClient(app) as client:
        response = client.get("/api/v1/attacks")

    assert response.status_code == 200
    body = response.json()
    assert body["page"] == {"number": 0, "size": 50, "total_elements": 19557, "total_pages": 392}
    assert len(body["content"]) == 50


def test_last_page_is_partial_and_has_no_overflow():
    with TestClient(app) as client:
        response = client.get("/api/v1/attacks?page=391&size=50")

    assert response.status_code == 200
    body = response.json()
    assert len(body["content"]) == 19557 - 391 * 50


def test_page_past_the_end_returns_empty_content():
    with TestClient(app) as client:
        response = client.get("/api/v1/attacks?page=999&size=50")

    assert response.status_code == 200
    body = response.json()
    assert body["content"] == []
    assert body["page"]["total_elements"] == 19557


def test_size_is_capped_at_200():
    with TestClient(app) as client:
        response = client.get("/api/v1/attacks?size=500")

    assert response.status_code == 422


def test_sort_by_status_code_ascending():
    with TestClient(app) as client:
        response = client.get("/api/v1/attacks?sort=status_code&order=asc&size=10")

    assert response.status_code == 200
    codes = [item["status_code"] for item in response.json()["content"]]
    assert codes == sorted(codes)


def test_filters_and_pagination_compose():
    with TestClient(app) as client:
        response = client.get("/api/v1/attacks?country=Netherlands&size=10")

    assert response.status_code == 200
    body = response.json()
    assert 0 < body["page"]["total_elements"] < 19557
    assert all(item["country"] == "Netherlands" for item in body["content"])
