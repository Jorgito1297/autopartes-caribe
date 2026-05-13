"""
AutoPartes Caribe SaaS — Modelo de Tenants
Cada junkyard / distribuidor que se suscribe es un Tenant
"""
import uuid
from datetime import datetime
from sqlalchemy import String, Integer, Boolean, Text, DateTime, Numeric
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func
from database import Base


class Tenant(Base):
    """
    Representa un negocio suscrito a la plataforma.
    Puede ser un junkyard en USA, un distribuidor en RD, etc.
    """
    __tablename__ = "tenants"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    # Identidad del negocio
    business_name: Mapped[str] = mapped_column(String(200), nullable=False)
    slug: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)  # URL: mi-junkyard.autopartescaribe.com
    email: Mapped[str] = mapped_column(String(200), unique=True, nullable=False)
    phone: Mapped[str | None] = mapped_column(String(30))
    country: Mapped[str | None] = mapped_column(String(50))   # 'US', 'DO', 'PR', 'JM'

    # Plan SaaS
    # starter | professional | enterprise
    plan: Mapped[str] = mapped_column(String(30), default="starter")
    plan_expires_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    active: Mapped[bool] = mapped_column(Boolean, default=True)

    # Facturación Stripe
    stripe_customer_id: Mapped[str | None] = mapped_column(String(100))
    stripe_subscription_id: Mapped[str | None] = mapped_column(String(100))

    # Configuración de integraciones (encriptadas en prod)
    integrations: Mapped[dict | None] = mapped_column(JSONB)
    # Ejemplo:
    # {
    #   "carpart": {"username": "...", "password": "..."},
    #   "shopify": {"shop_url": "...", "access_token": "..."},
    #   "lkq": {"api_key": "..."}
    # }

    # Límites por plan
    max_skus: Mapped[int] = mapped_column(Integer, default=500)
    max_channels: Mapped[int] = mapped_column(Integer, default=1)
    ai_enrichment: Mapped[bool] = mapped_column(Boolean, default=False)
    vin_search: Mapped[bool] = mapped_column(Boolean, default=False)
    whatsapp_bot: Mapped[bool] = mapped_column(Boolean, default=False)

    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())


class TenantUser(Base):
    """Usuarios que pertenecen a un Tenant."""
    __tablename__ = "tenant_users"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    tenant_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), nullable=False)
    email: Mapped[str] = mapped_column(String(200), nullable=False)
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)
    role: Mapped[str] = mapped_column(String(20), default="admin")  # admin | viewer
    active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
