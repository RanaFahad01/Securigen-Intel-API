import time

from fastapi import APIRouter, Request

router = APIRouter()

_start_time = time.monotonic()


@router.get("/health")
def get_health(request: Request):
    store = request.app.state.store
    return {
        "status": "healthy",
        "attacks_loaded": len(store.attacks),
        "indexes_built": True,
        "uptime_seconds": round(time.monotonic() - _start_time, 1),
    }
