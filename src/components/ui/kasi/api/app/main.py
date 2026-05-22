"""Dhatu CRM — FastAPI application entry point."""
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import get_settings
from app.core.database import init_db
from app.core.mongo import close_mongo
from app.routers import auth, farmers, sensors, stats, settings, ai

settings_cfg = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    await init_db()
    yield
    # Shutdown
    await close_mongo()


app = FastAPI(
    title="Dhatu CRM API",
    description="AI-powered bio-fertilizer CRM — FastAPI backend",
    version="1.0.0",
    lifespan=lifespan,
    docs_url="/docs" if not settings_cfg.is_production else None,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings_cfg.APP_CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(auth.router)
app.include_router(farmers.router)
app.include_router(sensors.router)
app.include_router(stats.router)
app.include_router(settings.router)
app.include_router(ai.router)


@app.get("/health")
async def health():
    return {"status": "ok", "version": "1.0.0"}
