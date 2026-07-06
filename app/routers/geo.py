from collections import defaultdict

from fastapi import APIRouter, Depends, Request

from app.data.filters import CommonFilters, filter_attacks, get_common_filters
from app.data.scanner_patterns import country_code_for
from app.models import AttackLog, CountryStat, GeoResponse
from app.utils.aggregation import most_common

router = APIRouter()


@router.get("/geo", response_model=GeoResponse)
def get_geo_distribution(request: Request, filters: CommonFilters = Depends(get_common_filters)):
    store = request.app.state.store
    filtered = filter_attacks(store, filters)
    total = len(filtered)

    groups: dict[str | None, list[AttackLog]] = defaultdict(list)
    for attack in filtered:
        groups[attack.country].append(attack)

    countries = []
    for country, attacks in groups.items():
        countries.append(
            CountryStat(
                country_code=country_code_for(country),
                country_name=country or "Unknown",
                count=len(attacks),
                percentage=round(len(attacks) / total * 100, 1) if total else 0.0,
                unique_ips=len({a.source_ip for a in attacks if a.source_ip}),
                top_scanner=most_common(a.scanner_type for a in attacks),
                top_path=most_common(a.path for a in attacks),
            )
        )

    countries.sort(key=lambda c: c.count, reverse=True)

    return GeoResponse(total_filtered=total, countries=countries)
