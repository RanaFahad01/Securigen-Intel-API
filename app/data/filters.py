from dataclasses import dataclass
from datetime import date

from fastapi import Query

from app.data.store import AttackStore
from app.models import AttackLog


@dataclass
class CommonFilters:
    country: str | None = None
    method: str | None = None
    status: int | None = None
    scanner: str | None = None
    from_date: str | None = None
    to_date: str | None = None
    path_contains: str | None = None


def get_common_filters(
    country: str | None = Query(None, description="Filter by country name"),
    method: str | None = Query(None, description="Filter by HTTP method"),
    status: int | None = Query(None, description="Filter by response status code"),
    scanner: str | None = Query(None, description="Filter by detected scanner type"),
    from_date: str | None = Query(None, description="Start date (YYYY-MM-DD), inclusive"),
    to_date: str | None = Query(None, description="End date (YYYY-MM-DD), inclusive"),
    path_contains: str | None = Query(None, description="Filter attacks where path contains this substring"),
) -> CommonFilters:
    return CommonFilters(
        country=country,
        method=method,
        status=status,
        scanner=scanner,
        from_date=from_date,
        to_date=to_date,
        path_contains=path_contains,
    )


def filter_attacks(store: AttackStore, filters: CommonFilters) -> list[AttackLog]:
    if filters.country is not None and filters.country in store.by_country:
        results = store.by_country[filters.country]
    elif filters.method is not None and filters.method in store.by_method:
        results = store.by_method[filters.method]
    elif filters.status is not None and filters.status in store.by_status:
        results = store.by_status[filters.status]
    else:
        results = store.attacks

    if filters.country is not None:
        results = [a for a in results if a.country == filters.country]
    if filters.method is not None:
        results = [a for a in results if a.method == filters.method]
    if filters.status is not None:
        results = [a for a in results if a.status_code == filters.status]
    if filters.scanner is not None:
        results = [a for a in results if a.scanner_type == filters.scanner]
    if filters.path_contains is not None:
        results = [a for a in results if filters.path_contains in a.path]
    if filters.from_date is not None:
        from_dt = date.fromisoformat(filters.from_date)
        results = [a for a in results if a.timestamp.date() >= from_dt]
    if filters.to_date is not None:
        to_dt = date.fromisoformat(filters.to_date)
        results = [a for a in results if a.timestamp.date() <= to_dt]

    return results
