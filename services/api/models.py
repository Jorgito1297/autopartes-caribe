"""
AutoPartes Caribe — Modelos SQLAlchemy
"""
import uuid
from datetime import datetime
from sqlalchemy import (
    String, Integer, Numeric, Boolean, Text,
    DateTime, ForeignKey, UniqueConstraint
)
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func
from database import Base


class Yard(Base):
    __tablename__ = "yards"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    source: Mapped[str] = mapped_column(String(50), nullable=False)
    location: Mapped[str | None] = mapped_column(String(200))
    zip_code: Mapped[str | None] = mapped_column(String(10))
    state: Mapped[str | None] = mapped_column(String(2))
    phone: Mapped[str | None] = mapped_column(String(30))
    active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    parts: Mapped[list["Part"]] = relationship("Part", back_populates="yard")


class Part(Base):
    __tablename__ = "parts"
    __table_args__ = (UniqueConstraint("source", "source_id"),)

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    source: Mapped[str] = mapped_column(String(50), nullable=False)
    source_id: Mapped[str] = mapped_column(String(150), nullable=False)
    internal_sku: Mapped[str | None] = mapped_column(String(100), unique=True)

    part_type_code: Mapped[str | None] = mapped_column(String(50))
    part_name_raw: Mapped[str | None] = mapped_column(Text)
    part_name_seo: Mapped[str | None] = mapped_column(Text)
    description_raw: Mapped[str | None] = mapped_column(Text)
    description_seo: Mapped[str | None] = mapped_column(Text)

    fitment: Mapped[dict | None] = mapped_column(JSONB)
    condition: Mapped[str | None] = mapped_column(String(20))
    grade: Mapped[str | None] = mapped_column(String(10))
    miles: Mapped[int | None] = mapped_column(Integer)
    location_row: Mapped[str | None] = mapped_column(String(20))
    location_bin: Mapped[str | None] = mapped_column(String(20))
    yard_id: Mapped[int | None] = mapped_column(ForeignKey("yards.id"))

    price_usd: Mapped[float | None] = mapped_column(Numeric(10, 2))
    cost_usd: Mapped[float | None] = mapped_column(Numeric(10, 2))
    msrp_usd: Mapped[float | None] = mapped_column(Numeric(10, 2))
    quantity: Mapped[int] = mapped_column(Integer, default=1)
    reserved: Mapped[int] = mapped_column(Integer, default=0)
    photos: Mapped[list | None] = mapped_column(JSONB)

    shopify_id: Mapped[str | None] = mapped_column(String(100))
    shopify_status: Mapped[str | None] = mapped_column(String(20))
    ebay_id: Mapped[str | None] = mapped_column(String(100))
    ebay_status: Mapped[str | None] = mapped_column(String(20))

    sync_status: Mapped[str] = mapped_column(String(30), default="PENDING")
    ai_enriched: Mapped[bool] = mapped_column(Boolean, default=False)
    last_synced_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    yard: Mapped["Yard | None"] = relationship("Yard", back_populates="parts")
    orders: Mapped[list["Order"]] = relationship("Order", back_populates="part")
    sync_logs: Mapped[list["SyncLog"]] = relationship("SyncLog", back_populates="part")


class Order(Base):
    __tablename__ = "orders"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    channel: Mapped[str] = mapped_column(String(30), nullable=False)
    channel_order_id: Mapped[str | None] = mapped_column(String(150))
    status: Mapped[str] = mapped_column(String(30), default="RECEIVED")

    part_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("parts.id"))
    quantity: Mapped[int] = mapped_column(Integer, default=1)
    sale_price_usd: Mapped[float | None] = mapped_column(Numeric(10, 2))

    destination_country: Mapped[str | None] = mapped_column(String(50))
    shipping_method: Mapped[str | None] = mapped_column(String(50))
    shipping_cost_usd: Mapped[float | None] = mapped_column(Numeric(10, 2))
    carrier: Mapped[str | None] = mapped_column(String(50))

    buyer_name: Mapped[str | None] = mapped_column(Text)
    buyer_email: Mapped[str | None] = mapped_column(Text)
    buyer_phone: Mapped[str | None] = mapped_column(Text)
    shipping_address: Mapped[dict | None] = mapped_column(JSONB)

    supplier_order_id: Mapped[str | None] = mapped_column(String(150))
    tracking_number: Mapped[str | None] = mapped_column(String(150))
    tracking_url: Mapped[str | None] = mapped_column(Text)
    notes: Mapped[str | None] = mapped_column(Text)

    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    part: Mapped["Part | None"] = relationship("Part", back_populates="orders")


class SyncLog(Base):
    __tablename__ = "sync_logs"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    part_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("parts.id", ondelete="SET NULL"))
    channel: Mapped[str | None] = mapped_column(String(30))
    operation: Mapped[str | None] = mapped_column(String(30))
    status: Mapped[str | None] = mapped_column(String(20))
    request: Mapped[dict | None] = mapped_column(JSONB)
    response: Mapped[dict | None] = mapped_column(JSONB)
    error_msg: Mapped[str | None] = mapped_column(Text)
    retry_count: Mapped[int] = mapped_column(Integer, default=0)
    duration_ms: Mapped[int | None] = mapped_column(Integer)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    part: Mapped["Part | None"] = relationship("Part", back_populates="sync_logs")
