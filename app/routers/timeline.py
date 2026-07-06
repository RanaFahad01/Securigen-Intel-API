from collections import defaultdict
from datetime import datetime, timedelta

from fastapi import APIRouter, Depends, Query, Request

from app.data.filters import CommonFilters, filter_attacks, get_common_filters
from app.models import TimelineBucket, TimelineResponse

router = APIRouter()


def _floor_to_bucket(ts: datetime, granularity: str) -> datetime:
    if granularity == "daily":
        return ts.replace(hour=0, minute=0, second=0, microsecond=0)
    return ts.replace(minute=0, second=0, microsecond=0)


@router.get("/timeline", response_model=TimelineResponse)
def get_timeline(
    request: Request,
    filters: CommonFilters = Depends(get_common_filters),
    granularity: str = Query("hourly", pattern="^(hourly|daily)$"),
):
    store = request.app.state.store
    filtered = filter_attacks(store, filters)

    if not filtered:
        return TimelineResponse(granularity=granularity, total_filtered=0, buckets=[])

    step = timedelta(days=1) if granularity == "daily" else timedelta(hours=1)

    counts: dict[datetime, int] = defaultdict(int)
    handled: dict[datetime, int] = defaultdict(int)
    unhandled: dict[datetime, int] = defaultdict(int)
    for attack in filtered:
        bucket_key = _floor_to_bucket(attack.timestamp, granularity)
        counts[bucket_key] += 1
        if attack.status_code == 404:
            unhandled[bucket_key] += 1
        else:
            handled[bucket_key] += 1

    first_bucket = _floor_to_bucket(min(counts), granularity)
    last_bucket = _floor_to_bucket(max(counts), granularity)

    buckets = []
    current = first_bucket
    while current <= last_bucket:
        buckets.append(
            TimelineBucket(
                timestamp=current,
                count=counts.get(current, 0),
                handled=handled.get(current, 0),
                unhandled=unhandled.get(current, 0),
            )
        )
        current += step

    return TimelineResponse(granularity=granularity, total_filtered=len(filtered), buckets=buckets)
