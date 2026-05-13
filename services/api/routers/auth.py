"""
AutoPartes Caribe SaaS — Router: Autenticación y Registro
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from pydantic import BaseModel, EmailStr

from database import get_db
from models_saas import Tenant, TenantUser
from auth import hash_password, verify_password, create_access_token

router = APIRouter()

# ─── Schemas ──────────────────────────────────────────────────────

PLAN_LIMITS = {
    "starter":      {"max_skus": 500,   "max_channels": 1, "ai_enrichment": False, "vin_search": False, "whatsapp_bot": False},
    "professional": {"max_skus": 5000,  "max_channels": 3, "ai_enrichment": True,  "vin_search": True,  "whatsapp_bot": False},
    "enterprise":   {"max_skus": 50000, "max_channels": 10,"ai_enrichment": True,  "vin_search": True,  "whatsapp_bot": True},
}

class RegisterRequest(BaseModel):
    business_name: str
    email: EmailStr
    password: str
    country: str = "DO"
    plan: str = "starter"

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

# ─── Endpoints ────────────────────────────────────────────────────

@router.post("/register")
async def registrar_negocio(req: RegisterRequest, db: AsyncSession = Depends(get_db)):
    """
    Registra un nuevo negocio en la plataforma SaaS.
    Crea el Tenant y el usuario administrador.
    """
    # Verificar email único
    existing = await db.execute(select(Tenant).where(Tenant.email == req.email))
    if existing.scalar_one_or_none():
        raise HTTPException(400, "Email ya registrado")

    # Generar slug único
    slug = req.business_name.lower().replace(" ", "-")[:50]

    plan = req.plan if req.plan in PLAN_LIMITS else "starter"
    limits = PLAN_LIMITS[plan]

    # Crear Tenant
    tenant = Tenant(
        business_name=req.business_name,
        slug=slug,
        email=req.email,
        country=req.country,
        plan=plan,
        **limits
    )
    db.add(tenant)
    await db.flush()

    # Crear usuario admin
    user = TenantUser(
        tenant_id=tenant.id,
        email=req.email,
        hashed_password=hash_password(req.password),
        role="admin",
    )
    db.add(user)
    await db.commit()

    token = create_access_token({"sub": str(user.id), "tenant_id": str(tenant.id)})

    return {
        "message": "✅ Negocio registrado exitosamente",
        "tenant_id": str(tenant.id),
        "plan": plan,
        "access_token": token,
        "token_type": "bearer",
    }


@router.post("/login")
async def iniciar_sesion(req: LoginRequest, db: AsyncSession = Depends(get_db)):
    """Login para usuarios de cualquier tenant."""
    result = await db.execute(
        select(TenantUser).where(TenantUser.email == req.email, TenantUser.active == True)
    )
    user = result.scalar_one_or_none()

    if not user or not verify_password(req.password, user.hashed_password):
        raise HTTPException(401, "Credenciales incorrectas")

    tenant = await db.get(Tenant, user.tenant_id)
    if not tenant or not tenant.active:
        raise HTTPException(403, "Cuenta suspendida. Contacta soporte.")

    token = create_access_token({"sub": str(user.id), "tenant_id": str(tenant.id)})

    return {
        "access_token": token,
        "token_type": "bearer",
        "tenant": {
            "id": str(tenant.id),
            "business_name": tenant.business_name,
            "plan": tenant.plan,
            "slug": tenant.slug,
        }
    }
