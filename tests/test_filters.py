import pytest

from app.data.filters import CommonFilters, filter_attacks
from app.data.loader import load_attack_store


@pytest.fixture(scope="module")
def store():
    return load_attack_store("attack_data/attacks.json")


def test_no_filters_returns_everything(store):
    results = filter_attacks(store, CommonFilters())
    assert len(results) == len(store.attacks)


def test_filter_by_country(store):
    results = filter_attacks(store, CommonFilters(country="Netherlands"))
    assert len(results) > 0
    assert all(a.country == "Netherlands" for a in results)


def test_filter_by_nonexistent_country(store):
    results = filter_attacks(store, CommonFilters(country="Atlantis"))
    assert results == []


def test_filter_by_method_and_status_compose_with_and(store):
    results = filter_attacks(store, CommonFilters(method="GET", status=404))
    assert len(results) > 0
    assert all(a.method == "GET" and a.status_code == 404 for a in results)


def test_filter_by_scanner(store):
    results = filter_attacks(store, CommonFilters(scanner="Postman"))
    assert len(results) > 0
    assert all(a.scanner_type == "Postman" for a in results)


def test_filter_by_path_contains(store):
    results = filter_attacks(store, CommonFilters(path_contains="actuator"))
    assert len(results) > 0
    assert all("actuator" in a.path for a in results)


def test_filter_by_date_range(store):
    results = filter_attacks(store, CommonFilters(from_date="2026-03-24", to_date="2026-03-24"))
    assert len(results) > 0
    assert all(a.timestamp.date().isoformat() == "2026-03-24" for a in results)


def test_filter_by_date_range_with_no_matches(store):
    results = filter_attacks(store, CommonFilters(from_date="2020-01-01", to_date="2020-01-02"))
    assert results == []


def test_multiple_filters_compose_with_and(store):
    results = filter_attacks(store, CommonFilters(country="Netherlands", method="GET"))
    assert len(results) > 0
    assert all(a.country == "Netherlands" and a.method == "GET" for a in results)
