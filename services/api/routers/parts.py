"""
AutoPartes Caribe — Router: Inventario de Piezas
"""
from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, or_
from uuid import UUID

from database import get_db
from models import Part

router = APIRouter()


@router.get("/")
async def listar_piezas(
    db: AsyncSession = Depends(get_db),
    status: str = Query(None, description="Filtrar por sync_status"),
    part_type: str = Query(None),
    year: int = Query(None),
    make: str = Query(None),
    model: str = Query(None),
    limit: int = Query(50, le=200),
    offset: int = 0,
):
    """Lista el inventario con filtros opcionales."""
    stmt = select(Part)
    if status:
        stmt = stmt.where(Part.sync_status == status)
    if part_type:
        stmt = stmt.where(Part.part_type_code == part_type.upper())
    if make:
        stmt = stmt.where(Part.fitment.contains([{"make": make}]))
    stmt = stmt.limit(limit).offset(offset).order_by(Part.created_at.desc())
    result = await db.execute(stmt)
    parts = result.scalars().all()
    return {"total": len(parts), "items": [_part_to_dict(p) for p in parts]}


@router.get("/{part_id}")
async def obtener_pieza(part_id: UUID, db: AsyncSession = Depends(get_db)):
    """Obtiene el detalle de una pieza específica."""
    part = await db.get(Part, part_id)
    if not part:
        raise HTTPException(status_code=404, detail="Pieza no encontrada")
    return _part_to_dict(part)


@router.get("/search/")
async def buscar_piezas(
    q: str = Query(..., description="Búsqueda por nombre"),
    db: AsyncSession = Depends(get_db),
    limit: int = Query(20, le=100),
):
    """Búsqueda de texto en nombre de pieza."""
    stmt = select(Part).where(
        or_(
            Part.part_name_seo.ilike(f"%{q}%"),
            Part.part_name_raw.ilike(f"%{q}%"),
        )
    ).limit(limit)
    result = await db.execute(stmt)
    parts = result.scalars().all()
    return {"query": q, "results": len(parts), "items": [_part_to_dict(p) for p in parts]}


def _part_to_dict(p: Part) -> dict:
    return {
        "id": str(p.id),
        "source": p.source,
        "sku": p.internal_sku,
        "name": p.part_name_seo or p.part_name_raw,
        "part_type": p.part_type_code,
        "condition": p.condition,
        "grade": p.grade,
        "miles": p.miles,
        "price_usd": float(p.price_usd) if p.price_usd else None,
        "quantity": p.quantity,
        "fitment": p.fitment,
        "photos": p.photos,
        "sync_status": p.sync_status,
        "ai_enriched": p.ai_enriched,
        "shopify_id": p.shopify_id,
    }
