-- ================================================================
-- AutoPartes Caribe — Esquema de Base de Datos
-- PostgreSQL 16
-- ================================================================

-- Extensiones
CREATE EXTENSION IF NOT EXISTS "pgcrypto";
CREATE EXTENSION IF NOT EXISTS "pg_trgm";   -- búsqueda de texto

-- ────────────────────────────────────────────────────────────────
-- TABLA: yards (patios / proveedores)
-- ────────────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS yards (
    id          SERIAL PRIMARY KEY,
    name        VARCHAR(200) NOT NULL,
    source      VARCHAR(50) NOT NULL,        -- 'carpart', 'lkq', 'copart', 'manual'
    location    VARCHAR(200),
    zip_code    VARCHAR(10),
    state       CHAR(2),
    phone       VARCHAR(30),
    active      BOOLEAN DEFAULT TRUE,
    created_at  TIMESTAMPTZ DEFAULT NOW()
);

-- ────────────────────────────────────────────────────────────────
-- TABLA: parts (inventario normalizado)
-- ────────────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS parts (
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    source          VARCHAR(50)  NOT NULL,
    source_id       VARCHAR(150) NOT NULL,
    internal_sku    VARCHAR(100) UNIQUE,

    -- Identidad de la pieza
    part_type_code  VARCHAR(50),            -- 'ALT', 'ENG', 'TRANS', 'HDL', etc.
    part_name_raw   TEXT,
    part_name_seo   TEXT,                   -- generado por IA
    description_raw TEXT,
    description_seo TEXT,                   -- generado por IA

    -- Compatibilidad (JSONB para flexibilidad)
    -- Ejemplo: [{"year": 2018, "make": "Toyota", "model": "Corolla", "engine": "1.8L", "trim": "LE"}]
    fitment         JSONB,

    -- Condición física
    condition       VARCHAR(20),            -- 'OEM', 'Remanufactured', 'Aftermarket'
    grade           VARCHAR(10),            -- 'A', 'B', 'C'
    miles           INTEGER,
    location_row    VARCHAR(20),
    location_bin    VARCHAR(20),
    yard_id         INTEGER REFERENCES yards(id),

    -- Precios
    price_usd       NUMERIC(10,2),
    cost_usd        NUMERIC(10,2),
    msrp_usd        NUMERIC(10,2),

    -- Stock
    quantity        INTEGER DEFAULT 1,
    reserved        INTEGER DEFAULT 0,

    -- Media
    photos          JSONB,                  -- [{url, alt_text, source}]

    -- IDs en canales de venta
    shopify_id      VARCHAR(100),
    shopify_status  VARCHAR(20),
    ebay_id         VARCHAR(100),
    ebay_status     VARCHAR(20),

    -- Estado de sincronización
    -- PENDING → ENRICHING → READY → PUBLISHING → LIVE → SOLD → ARCHIVED
    sync_status     VARCHAR(30) DEFAULT 'PENDING',
    ai_enriched     BOOLEAN DEFAULT FALSE,
    last_synced_at  TIMESTAMPTZ,
    created_at      TIMESTAMPTZ DEFAULT NOW(),
    updated_at      TIMESTAMPTZ DEFAULT NOW(),

    UNIQUE(source, source_id)
);

CREATE INDEX idx_parts_sync_status   ON parts(sync_status);
CREATE INDEX idx_parts_fitment       ON parts USING GIN(fitment);
CREATE INDEX idx_parts_part_type     ON parts(part_type_code);
CREATE INDEX idx_parts_name_search   ON parts USING GIN(part_name_seo gin_trgm_ops);

-- ────────────────────────────────────────────────────────────────
-- TABLA: orders (pedidos)
-- ────────────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS orders (
    id                  UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    channel             VARCHAR(30) NOT NULL,       -- 'shopify', 'whatsapp', 'manual'
    channel_order_id    VARCHAR(150),

    -- Estado: RECEIVED → VALIDATED → SENT_TO_SUPPLIER → SHIPPED → DELIVERED → CANCELLED
    status              VARCHAR(30) DEFAULT 'RECEIVED',

    part_id             UUID REFERENCES parts(id),
    quantity            INTEGER DEFAULT 1,
    sale_price_usd      NUMERIC(10,2),

    -- Destino Caribe
    destination_country VARCHAR(50),                -- 'DO', 'PR', 'JM', 'TT'
    shipping_method     VARCHAR(50),                -- 'aereo', 'maritimo', 'courier'
    shipping_cost_usd   NUMERIC(10,2),
    carrier             VARCHAR(50),                -- 'DHL', 'FedEx', 'BM Cargo', etc.

    -- Cliente
    buyer_name          TEXT,
    buyer_email         TEXT,
    buyer_phone         TEXT,
    shipping_address    JSONB,

    -- Proveedor
    supplier_order_id   VARCHAR(150),
    tracking_number     VARCHAR(150),
    tracking_url        TEXT,

    notes               TEXT,
    created_at          TIMESTAMPTZ DEFAULT NOW(),
    updated_at          TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX idx_orders_status  ON orders(status);
CREATE INDEX idx_orders_channel ON orders(channel);

-- ────────────────────────────────────────────────────────────────
-- TABLA: sync_logs (auditoría de sincronización)
-- ────────────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS sync_logs (
    id          UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    part_id     UUID REFERENCES parts(id) ON DELETE SET NULL,
    channel     VARCHAR(30),
    operation   VARCHAR(30),    -- 'CREATE', 'UPDATE', 'DELETE', 'PRICE_CHANGE', 'SOLD_OUT'
    status      VARCHAR(20),    -- 'SUCCESS', 'FAILED', 'RETRY'
    request     JSONB,
    response    JSONB,
    error_msg   TEXT,
    retry_count INTEGER DEFAULT 0,
    duration_ms INTEGER,
    created_at  TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX idx_sync_logs_status  ON sync_logs(status);
CREATE INDEX idx_sync_logs_part    ON sync_logs(part_id);
CREATE INDEX idx_sync_logs_created ON sync_logs(created_at DESC);

-- ────────────────────────────────────────────────────────────────
-- TABLA: vin_searches (búsquedas de clientes)
-- ────────────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS vin_searches (
    id          UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    vin         VARCHAR(17) NOT NULL,
    decoded     JSONB,           -- respuesta NHTSA decodificada
    buyer_phone VARCHAR(30),
    buyer_email TEXT,
    results     JSONB,           -- piezas encontradas
    created_at  TIMESTAMPTZ DEFAULT NOW()
);

-- Trigger: actualizar updated_at automáticamente
CREATE OR REPLACE FUNCTION update_updated_at()
RETURNS TRIGGER AS $$
BEGIN NEW.updated_at = NOW(); RETURN NEW; END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_parts_updated_at
    BEFORE UPDATE ON parts
    FOR EACH ROW EXECUTE FUNCTION update_updated_at();

CREATE TRIGGER trg_orders_updated_at
    BEFORE UPDATE ON orders
    FOR EACH ROW EXECUTE FUNCTION update_updated_at();
