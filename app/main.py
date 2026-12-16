from fastapi import FastAPI

from app.modules.zones.router import router as zones_router

app = FastAPI(title="SmartLogi API")

app.include_router(
    zones_router,
    prefix="/api"
)