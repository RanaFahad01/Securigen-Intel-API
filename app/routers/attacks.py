from fastapi import APIRouter, Depends, Query, Request

from app.data.filters import CommonFilters, filter_attacks, get_common_filters
from app.models import AttackListItem, AttacksListResponse, PageInfoModel
from app.utils.pagination import paginate

router = APIRouter()

SORT_KEYS = {
    "timestamp": lambda a: a.timestamp,
    "country": lambda a: a.country or "",
    "status_code": lambda a: a.status_code or 0,
    "path": lambda a: a.path,
}


@router.get("/attacks", response_model=AttacksListResponse)
def list_attacks(
    request: Request,
    filters: CommonFilters = Depends(get_common_filters),
    page: int = Query(0, ge=0),
    size: int = Query(50, ge=1, le=200),
    sort: str = Query("timestamp", pattern="^(timestamp|country|status_code|path)$"),
    order: str = Query("desc", pattern="^(asc|desc)$"),
):
    store = request.app.state.store
    filtered = filter_attacks(store, filters)

    sorted_attacks = sorted(filtered, key=SORT_KEYS[sort], reverse=(order == "desc"))
    content, page_info = paginate(sorted_attacks, page, size)

    return AttacksListResponse(
        content=[AttackListItem(**a.model_dump()) for a in content],
        page=PageInfoModel(
            number=page_info.number,
            size=page_info.size,
            total_elements=page_info.total_elements,
            total_pages=page_info.total_pages,
        ),
    )
