"""
AutoPartes Caribe — Worker de Ingesta
Polling periódico de Car-Part.com y normalización de datos
"""
import asyncio
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), "../services"))

import structlog
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

# Importar módulos del sistema
sys.path.append(os.path.join(os.path.dirname(__file__), "../services/api"))
sys.path.append(os.path.join(os.path.dirname(__file__), "../services/ingestion"))
sys.path.append(os.path.join(os.path.dirname(__file__), "../services/enrichment"))

from config import get_settings
from database import AsyncSessionLocal
from models import Part, Yard

log = structlog.get_logger()
settings = get_settings()

# Piezas prioritarias para el mercado Caribe
PRIORITY_SEARCHES = [
    # (part_type, year, make, model, zip_code)
    ("ENG", 2018, "Toyota", "Corolla", "33101"),   # Miami
    ("ENG", 2017, "Honda", "Civic", "33101"),
    ("ENG", 2019, "Toyota", "RAV4", "33101"),
    ("TRANS", 2018, "Toyota", "Corolla", "33101"),
    ("TRANS", 2017, "Honda", "Civic", "33101"),
    ("HDL", 2018, "Toyota", "Corolla", "33101"),   # Headlights
    ("HDL", 2016, "Hyundai", "Sonata", "33101"),
    ("ECU", 2018, "Toyota", "Corolla", "33101"),
    ("BCM", 2017, "Honda", "Civic", "33101"),
    ("STRG", 2018, "Toyota", "Corolla", "33101"),  # Steering
]


async def poll_carpart():
    """
    Tarea principal de polling: busca inventario en Car-Part.com
    y lo guarda/actualiza en la base de datos.
    """
    if not settings.carpart_username:
        log.warning("Car-Part.com no configurado. Usando datos de demostración.")
        await ingest_demo_data()
        return

    try:
        from ingestion.carpart_client import CarPartClient
        client = CarPartClient(settings.carpart_username, settings.carpart_password)
    except Exception as e:
        log.error("Error inicializando CarPartClient", error=str(e))
        return

    async with AsyncSessionLocal() as db:
        for search_params in PRIORITY_SEARCHES:
            part_type, year, make, model, zip_code = search_params
            log.info("Buscando", part_type=part_type, year=year, make=make, model=model)
            try:
                parts = client.search_inventory(part_type, year, make, model, zip_code)
                await upsert_parts(db, parts)
                await asyncio.sleep(1)  # Respetar rate limits
            except Exception as e:
                log.error("Error en búsqueda", error=str(e), params=search_params)


async def upsert_parts(db: AsyncSession, parts: list[dict]):
    """Inserta o actualiza piezas en la base de datos."""
    for p in parts:
        stmt = select(Part).where(
            Part.source == p["source"],
            Part.source_id == p["source_id"]
        )
        result = await db.execute(stmt)
        existing = result.scalar_one_or_none()

        if existing:
            # Actualizar si cambió precio o stock
            existing.price_usd = p.get("price_usd")
            existing.quantity = p.get("quantity", 1)
            existing.sync_status = "READY" if existing.ai_enriched else existing.sync_status
        else:
            # Nueva pieza
            part = Part(
                source=p["source"],
                source_id=p["source_id"],
                part_type_code=p.get("part_type_code"),
                part_name_raw=p.get("part_name_raw"),
                condition=p.get("condition"),
                grade=p.get("grade"),
                miles=p.get("miles"),
                price_usd=p.get("price_usd"),
                quantity=p.get("quantity", 1),
                fitment=p.get("fitment"),
                photos=p.get("photos"),
                sync_status="PENDING",
            )
            db.add(part)

    await db.commit()
    log.info(f"Upserted {len(parts)} piezas")


async def ingest_demo_data():
    """Datos de demostración cuando Car-Part.com no está configurado."""
    demo_parts = [
        {
            "source": "demo", "source_id": "DEMO-001",
            "part_type_code": "ENG", "part_name_raw": "Engine Assembly",
            "condition": "OEM", "grade": "A", "miles": 85000,
            "price_usd": 1850.00, "quantity": 1,
            "fitment": [{"year": 2018, "make": "Toyota", "model": "Corolla", "engine": "1.8L", "trim": "LE"}],
            "photos": [],
        },
        {
            "source": "demo", "source_id": "DEMO-002",
            "part_type_code": "HDL", "part_name_raw": "Headlight Assembly LED Left",
            "condition": "OEM", "grade": "A", "miles": 45000,
            "price_usd": 285.00, "quantity": 1,
            "fitment": [{"year": 2017, "make": "Honda", "model": "Civic", "engine": "1.5T", "trim": "EX"}],
            "photos": [],
        },
    ]
    async with AsyncSessionLocal() as db:
        await upsert_parts(db, demo_parts)
    log.info("Datos de demostración cargados")


async def main():
    scheduler = AsyncIOScheduler()
    # Ejecutar polling cada 15 minutos
    scheduler.add_job(poll_carpart, "interval", minutes=15, id="poll_carpart")
    scheduler.start()
    log.info("Worker de ingesta iniciado. Polling cada 15 minutos.")

    # Primera ejecución inmediata
    await poll_carpart()

    try:
        await asyncio.Event().wait()
    except (KeyboardInterrupt, SystemExit):
        scheduler.shutdown()
        log.info("Worker detenido.")


if __name__ == "__main__":
    asyncio.run(main())
