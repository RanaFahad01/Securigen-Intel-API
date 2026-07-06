from collections import defaultdict

from fastapi import APIRouter, Depends, Request

from app.data.filters import CommonFilters, filter_attacks, get_common_filters
from app.models import HeatmapCell, HeatmapResponse

router = APIRouter()

DAY_NAMES = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


@router.get("/heatmap", response_model=HeatmapResponse)
def get_heatmap(request: Request, filters: CommonFilters = Depends(get_common_filters)):
    store = request.app.state.store
    filtered = filter_attacks(store, filters)

    counts: dict[tuple[int, int], int] = defaultdict(int)
    for attack in filtered:
        counts[(attack.timestamp.weekday(), attack.timestamp.hour)] += 1

    cells = [
        HeatmapCell(day=day, day_name=DAY_NAMES[day], hour=hour, count=counts.get((day, hour), 0))
        for day in range(7)
        for hour in range(24)
    ]

    return HeatmapResponse(total_filtered=len(filtered), cells=cells)
