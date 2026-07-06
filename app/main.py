from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.data.loader import load_attack_store
from app.routers import attacks, geo, health, heatmap, paths, scanners, summary, timeline


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.store = load_attack_store(settings.attack_data_path)
    yield


app = FastAPI(
    title="SecuriGen Intelligence API",
    description="Threat intelligence API serving real attack requests captured by a SecuriGen honeypot",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_url, "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["GET"],
    allow_headers=["*"],
)

app.include_router(summary.router, prefix="/api/v1")
app.include_router(attacks.router, prefix="/api/v1")
app.include_router(geo.router, prefix="/api/v1")
app.include_router(timeline.router, prefix="/api/v1")
app.include_router(paths.router, prefix="/api/v1")
app.include_router(scanners.router, prefix="/api/v1")
app.include_router(heatmap.router, prefix="/api/v1")
app.include_router(health.router, prefix="/api/v1")
