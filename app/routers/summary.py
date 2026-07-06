from fastapi import APIRouter, Depends, Request

from app.data.filters import CommonFilters, filter_attacks, get_common_filters
from app.models import DateRange, SummaryResponse
from app.utils.aggregation import most_common

router = APIRouter()


@router.get("/summary", response_model=SummaryResponse)
def get_summary(request: Request, filters: CommonFilters = Depends(get_common_filters)):
    store = request.app.state.store
    filtered = filter_attacks(store, filters)

    total = len(filtered)
    if total == 0:
        return SummaryResponse(
            total_attacks=0,
            unique_source_ips=0,
            unique_countries=0,
            date_range=DateRange(),
            handled_count=0,
            unhandled_count=0,
            coverage_ratio=0.0,
            top_country=None,
            top_scanner=None,
            top_path=None,
            attacks_per_day_avg=0.0,
            cve_ids=[],
        )

    unique_ips = {a.source_ip for a in filtered if a.source_ip}
    unique_countries = {a.country for a in filtered if a.country}
    # handled = matched a real route (401/403/200), unhandled = fell to the 404 catch-all
    unhandled_count = sum(1 for a in filtered if a.status_code == 404)
    handled_count = total - unhandled_count

    timestamps = [a.timestamp for a in filtered]
    from_ts, to_ts = min(timestamps), max(timestamps)
    days_span = max((to_ts.date() - from_ts.date()).days + 1, 1)

    return SummaryResponse(
        total_attacks=total,
        unique_source_ips=len(unique_ips),
        unique_countries=len(unique_countries),
        date_range=DateRange(**{"from": from_ts, "to": to_ts}),
        handled_count=handled_count,
        unhandled_count=unhandled_count,
        coverage_ratio=round(handled_count / total, 3),
        top_country=most_common(a.country for a in filtered),
        top_scanner=most_common(a.scanner_type for a in filtered),
        top_path=most_common(a.path for a in filtered),
        attacks_per_day_avg=round(total / days_span, 1),
        cve_ids=filtered[0].cve_ids,
    )
