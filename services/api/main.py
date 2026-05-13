"""
AutoPartes Caribe — FastAPI Main Application
Punto de entrada principal del middleware
"""
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import structlog

from config import get_settings
from routers import parts, orders, webhooks, vin, dashboard, auth, billing

log = structlog.get_logger()
settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    log.info("🚗 AutoPartes Caribe API iniciando...", env=settings.app_env)
    yield
    log.info("API apagándose...")


app = FastAPI(
    title="AutoPartes Caribe API",
    description="Middleware de integración Car-Part.com ↔ Shopify ↔ Caribe",
    version="1.0.0",
    lifespan=lifespan,
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # Restringir en producción
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(parts.router,     prefix="/api/v1/parts",     tags=["Inventario"])
app.include_router(orders.router,    prefix="/api/v1/orders",    tags=["Pedidos"])
app.include_router(webhooks.router,  prefix="/api/v1/webhooks",  tags=["Webhooks"])
app.include_router(vin.router,       prefix="/api/v1/vin",       tags=["VIN Search"])
app.include_router(dashboard.router, prefix="/api/v1/dashboard", tags=["Dashboard"])
app.include_router(auth.router,      prefix="/api/v1/auth",      tags=["Autenticación"])
app.include_router(billing.router,   prefix="/api/v1/billing",   tags=["Planes & Facturación"])


@app.get("/health", tags=["Sistema"])
async def health():
    return {"status": "ok", "service": "autopartes-caribe-api", "version": "1.0.0"}
