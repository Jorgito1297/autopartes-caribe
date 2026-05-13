"""
AutoPartes Caribe — Router: Dashboard de Monitoreo
KPIs en tiempo real del sistema
"""
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from database import get_db
from models import Part, Order, SyncLog

router = APIRouter()


@router.get("/stats")
async def estadisticas_generales(db: AsyncSession = Depends(get_db)):
    """Dashboard principal con KPIs del sistema."""

    # Conteos de inventario por estado
    inv_query = await db.execute(
        select(Part.sync_status, func.count(Part.id))
        .group_by(Part.sync_status)
    )
    inventory_by_status = {row[0]: row[1] for row in inv_query.all()}

    # Pedidos por estado
    ord_query = await db.execute(
        select(Order.status, func.count(Order.id))
        .group_by(Order.status)
    )
    orders_by_status = {row[0]: row[1] for row in ord_query.all()}

    # Errores de sync últimas 24h
    from datetime import datetime, timedelta
    since = datetime.utcnow() - timedelta(hours=24)
    err_query = await db.execute(
        select(func.count(SyncLog.id))
        .where(SyncLog.status == "FAILED")
        .where(SyncLog.created_at >= since)
    )
    errors_24h = err_query.scalar()

    # Total inventario
    total_parts = await db.execute(select(func.count(Part.id)))

    return {
        "inventory": {
            "total": total_parts.scalar(),
            "by_status": inventory_by_status,
        },
        "orders": {
            "by_status": orders_by_status,
        },
        "sync": {
            "errors_last_24h": errors_24h,
        },
    }
