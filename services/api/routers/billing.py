"""
AutoPartes Caribe SaaS — Billing con Stripe
Gestión de suscripciones y upgrades de plan
"""
import stripe
from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.ext.asyncio import AsyncSession
from pydantic import BaseModel

from config import get_settings
from database import get_db
from models_saas import Tenant
from auth import get_current_tenant

settings = get_settings()
stripe.api_key = settings.stripe_secret_key

router = APIRouter()

# ─── Precios Stripe (crear en dashboard.stripe.com) ───────────────
STRIPE_PRICES = {
    "starter":      "price_STARTER_ID",       # $49/mes
    "professional": "price_PROFESSIONAL_ID",   # $149/mes
    "enterprise":   "price_ENTERPRISE_ID",     # $399/mes
}

PLAN_LIMITS = {
    "starter":      {"max_skus": 500,   "max_channels": 1, "ai_enrichment": False, "vin_search": False},
    "professional": {"max_skus": 5000,  "max_channels": 3, "ai_enrichment": True,  "vin_search": True},
    "enterprise":   {"max_skus": 50000, "max_channels": 10,"ai_enrichment": True,  "vin_search": True},
}


class UpgradeRequest(BaseModel):
    plan: str
    success_url: str = "https://app.autopartescaribe.com/billing/success"
    cancel_url: str = "https://app.autopartescaribe.com/billing/cancel"


@router.post("/create-checkout")
async def crear_checkout(
    req: UpgradeRequest,
    tenant: Tenant = Depends(get_current_tenant),
    db: AsyncSession = Depends(get_db),
):
    """Crea sesión de pago en Stripe Checkout para upgrade de plan."""
    if req.plan not in STRIPE_PRICES:
        raise HTTPException(400, f"Plan inválido. Opciones: {list(STRIPE_PRICES.keys())}")

    # Crear o recuperar customer en Stripe
    if not tenant.stripe_customer_id:
        customer = stripe.Customer.create(
            email=tenant.email,
            name=tenant.business_name,
            metadata={"tenant_id": str(tenant.id)},
        )
        tenant.stripe_customer_id = customer.id
        await db.commit()

    session = stripe.checkout.Session.create(
        customer=tenant.stripe_customer_id,
        payment_method_types=["card"],
        line_items=[{"price": STRIPE_PRICES[req.plan], "quantity": 1}],
        mode="subscription",
        success_url=req.success_url + "?session_id={CHECKOUT_SESSION_ID}",
        cancel_url=req.cancel_url,
        metadata={"tenant_id": str(tenant.id), "plan": req.plan},
    )
    return {"checkout_url": session.url, "session_id": session.id}


@router.post("/webhook/stripe")
async def stripe_webhook(request: Request, db: AsyncSession = Depends(get_db)):
    """
    Webhook de Stripe para activar/desactivar planes automáticamente.
    Registrar en: dashboard.stripe.com → Webhooks
    """
    payload = await request.body()
    sig_header = request.headers.get("stripe-signature")

    try:
        event = stripe.Webhook.construct_event(
            payload, sig_header, settings.stripe_webhook_secret
        )
    except stripe.error.SignatureVerificationError:
        raise HTTPException(400, "Firma Stripe inválida")

    if event["type"] == "checkout.session.completed":
        session = event["data"]["object"]
        tenant_id = session["metadata"]["tenant_id"]
        plan = session["metadata"]["plan"]
        sub_id = session["subscription"]

        tenant = await db.get(Tenant, tenant_id)
        if tenant:
            tenant.plan = plan
            tenant.stripe_subscription_id = sub_id
            limits = PLAN_LIMITS.get(plan, {})
            for key, val in limits.items():
                setattr(tenant, key, val)
            await db.commit()

    elif event["type"] == "customer.subscription.deleted":
        sub = event["data"]["object"]
        # Degradar a starter si cancelan
        from sqlalchemy import select
        result = await db.execute(
            select(Tenant).where(Tenant.stripe_subscription_id == sub["id"])
        )
        tenant = result.scalar_one_or_none()
        if tenant:
            tenant.plan = "starter"
            tenant.stripe_subscription_id = None
            for key, val in PLAN_LIMITS["starter"].items():
                setattr(tenant, key, val)
            await db.commit()

    return {"received": True}


@router.get("/plans")
async def ver_planes():
    """Retorna los planes disponibles con sus características."""
    return {
        "plans": [
            {
                "id": "starter",
                "name": "Starter",
                "price_usd_month": 49,
                "max_skus": 500,
                "max_channels": 1,
                "ai_enrichment": False,
                "vin_search": False,
                "whatsapp_bot": False,
                "ideal_for": "Negocios pequeños, prueba de concepto",
            },
            {
                "id": "professional",
                "name": "Professional",
                "price_usd_month": 149,
                "max_skus": 5000,
                "max_channels": 3,
                "ai_enrichment": True,
                "vin_search": True,
                "whatsapp_bot": False,
                "ideal_for": "Distribuidores medianos, múltiples canales",
            },
            {
                "id": "enterprise",
                "name": "Enterprise",
                "price_usd_month": 399,
                "max_skus": 50000,
                "max_channels": 10,
                "ai_enrichment": True,
                "vin_search": True,
                "whatsapp_bot": True,
                "ideal_for": "Junkyards grandes, operación Caribe completa",
            },
        ]
    }
