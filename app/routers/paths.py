from collections import defaultdict

from fastapi import APIRouter, Depends, Query, Request

from app.data.filters import CommonFilters, filter_attacks, get_common_filters
from app.models import AttackLog, PathsResponse, PathStat
from app.utils.aggregation import most_common

router = APIRouter()


@router.get("/paths", response_model=PathsResponse)
def get_top_paths(
    request: Request,
    filters: CommonFilters = Depends(get_common_filters),
    limit: int = Query(25, ge=1, le=100),
    handled_only: bool = Query(False),
    unhandled_only: bool = Query(False),
):
    store = request.app.state.store
    filtered = filter_attacks(store, filters)

    if handled_only:
        filtered = [a for a in filtered if a.status_code != 404]
    elif unhandled_only:
        filtered = [a for a in filtered if a.status_code == 404]

    total = len(filtered)

    groups: dict[str, list[AttackLog]] = defaultdict(list)
    for attack in filtered:
        groups[attack.path].append(attack)

    paths = []
    for path, attacks in groups.items():
        paths.append(
            PathStat(
                path=path,
                count=len(attacks),
                percentage=round(len(attacks) / total * 100, 1) if total else 0.0,
                methods=sorted({a.method for a in attacks}),
                status_codes=sorted({a.status_code for a in attacks if a.status_code is not None}),
                top_country=most_common(a.country for a in attacks),
            )
        )

    paths.sort(key=lambda p: p.count, reverse=True)

    return PathsResponse(total_filtered=total, unique_paths=len(groups), paths=paths[:limit])
