"""
AutoPartes Caribe — Router: Webhooks
Recibe eventos de Shopify, WhatsApp y otros canales
"""
import hmac
import hashlib
import json
from fastapi import APIRouter, Request, HTTPException, Header
from config import get_settings

router = APIRouter()
settings = get_settings()


def _verify_shopify_hmac(body: bytes, hmac_header: str) -> bool:
    """Verifica la firma HMAC de Shopify para seguridad."""
    secret = settings.shopify_webhook_secret.encode()
    computed = hmac.new(secret, body, hashlib.sha256).hexdigest()
    return hmac.compare_digest(computed, hmac_header or "")


@router.post("/shopify/orders/create")
async def shopify_orden_creada(
    request: Request,
    x_shopify_hmac_sha256: str = Header(None),
):
    """
    Webhook: nuevo pedido en Shopify.
    Disparado cuando un cliente compra en la tienda.
    """
    body = await request.body()

    if settings.shopify_webhook_secret:
        if not _verify_shopify_hmac(body, x_shopify_hmac_sha256):
            raise HTTPException(401, "Firma HMAC inválida")

    order_data = json.loads(body)

    # TODO: Procesar pedido → reservar pieza → enviar a proveedor
    return {
        "received": True,
        "shopify_order_id": order_data.get("id"),
        "status": "queued_for_processing",
    }


@router.post("/shopify/inventory/update")
async def shopify_inventario_actualizado(request: Request):
    """
    Webhook: cambio de inventario desde Shopify.
    Sincroniza con nuestra DB.
    """
    body = await request.body()
    data = json.loads(body)
    return {"received": True, "inventory_item_id": data.get("inventory_item_id")}


@router.post("/whatsapp/message")
async def whatsapp_mensaje(request: Request):
    """
    Recibe mensajes de WhatsApp Business API.
    Para consultas de clientes sobre disponibilidad y precios.
    """
    body = await request.body()
    data = json.loads(body)
    # TODO: Conectar con bot de WhatsApp para respuesta automática
    return {"status": "received"}
