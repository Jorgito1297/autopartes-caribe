"""
AutoPartes Caribe — Router: Pedidos
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import UUID
from pydantic import BaseModel

from database import get_db
from models import Order, Part

router = APIRouter()


class CreateOrderRequest(BaseModel):
    part_id: UUID
    channel: str = "manual"
    quantity: int = 1
    buyer_name: str
    buyer_email: str | None = None
    buyer_phone: str | None = None
    destination_country: str      # 'DO', 'PR', 'JM', 'TT'
    shipping_method: str          # 'aereo', 'maritimo', 'courier'
    shipping_address: dict


@router.post("/")
async def crear_pedido(req: CreateOrderRequest, db: AsyncSession = Depends(get_db)):
    """Crea un pedido nuevo y reserva la pieza."""
    # Verificar disponibilidad
    part = await db.get(Part, req.part_id)
    if not part:
        raise HTTPException(404, "Pieza no encontrada")
    available = part.quantity - part.reserved
    if available < req.quantity:
        raise HTTPException(400, f"Stock insuficiente. Disponible: {available}")

    # Reservar
    part.reserved += req.quantity

    # Crear pedido
    order = Order(
        channel=req.channel,
        part_id=req.part_id,
        quantity=req.quantity,
        sale_price_usd=part.price_usd,
        buyer_name=req.buyer_name,
        buyer_email=req.buyer_email,
        buyer_phone=req.buyer_phone,
        destination_country=req.destination_country,
        shipping_method=req.shipping_method,
        shipping_address=req.shipping_address,
        status="RECEIVED",
    )
    db.add(order)
    await db.flush()

    return {"order_id": str(order.id), "status": "RECEIVED", "message": "Pedido creado exitosamente"}


@router.get("/{order_id}")
async def obtener_pedido(order_id: UUID, db: AsyncSession = Depends(get_db)):
    """Estado de un pedido con tracking."""
    order = await db.get(Order, order_id)
    if not order:
        raise HTTPException(404, "Pedido no encontrado")
    return {
        "id": str(order.id),
        "status": order.status,
        "carrier": order.carrier,
        "tracking_number": order.tracking_number,
        "tracking_url": order.tracking_url,
        "destination": order.destination_country,
        "shipping_method": order.shipping_method,
    }
