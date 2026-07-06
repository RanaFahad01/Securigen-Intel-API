from collections import defaultdict

from fastapi import APIRouter, Depends, Request

from app.data.filters import CommonFilters, filter_attacks, get_common_filters
from app.models import AttackLog, ScannerStat, ScannersResponse
from app.utils.aggregation import most_common, top_n

router = APIRouter()


@router.get("/scanners", response_model=ScannersResponse)
def get_scanner_breakdown(request: Request, filters: CommonFilters = Depends(get_common_filters)):
    store = request.app.state.store
    filtered = filter_attacks(store, filters)
    total = len(filtered)

    groups: dict[str, list[AttackLog]] = defaultdict(list)
    for attack in filtered:
        groups[attack.scanner_type].append(attack)

    scanner_types = []
    for scanner, attacks in groups.items():
        scanner_types.append(
            ScannerStat(
                scanner=scanner,
                count=len(attacks),
                percentage=round(len(attacks) / total * 100, 1) if total else 0.0,
                unique_ips=len({a.source_ip for a in attacks if a.source_ip}),
                top_country=most_common(a.country for a in attacks),
                top_paths=top_n((a.path for a in attacks), 3),
            )
        )

    scanner_types.sort(key=lambda s: s.count, reverse=True)

    return ScannersResponse(total_filtered=total, scanner_types=scanner_types)
