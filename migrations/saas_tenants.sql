-- ================================================================
-- AutoPartes Caribe SaaS — Tablas adicionales de Multi-tenancy
-- Ejecutar DESPUÉS de init.sql
-- ================================================================

-- ────────────────────────────────────────────────────────────────
-- TABLA: tenants (negocios suscritos a la plataforma)
-- ────────────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS tenants (
    id                      UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    business_name           VARCHAR(200) NOT NULL,
    slug                    VARCHAR(100) UNIQUE NOT NULL,
    email                   VARCHAR(200) UNIQUE NOT NULL,
    phone                   VARCHAR(30),
    country                 VARCHAR(50),

    -- Plan SaaS
    plan                    VARCHAR(30) DEFAULT 'starter',
    plan_expires_at         TIMESTAMPTZ,
    active                  BOOLEAN DEFAULT TRUE,

    -- Stripe
    stripe_customer_id      VARCHAR(100),
    stripe_subscription_id  VARCHAR(100),

    -- Configuración de integraciones (en prod: encriptar con pgcrypto)
    integrations            JSONB,

    -- Límites por plan
    max_skus                INTEGER DEFAULT 500,
    max_channels            INTEGER DEFAULT 1,
    ai_enrichment           BOOLEAN DEFAULT FALSE,
    vin_search              BOOLEAN DEFAULT FALSE,
    whatsapp_bot            BOOLEAN DEFAULT FALSE,

    created_at              TIMESTAMPTZ DEFAULT NOW(),
    updated_at              TIMESTAMPTZ DEFAULT NOW()
);

-- ────────────────────────────────────────────────────────────────
-- TABLA: tenant_users (usuarios por negocio)
-- ────────────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS tenant_users (
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id       UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
    email           VARCHAR(200) NOT NULL,
    hashed_password VARCHAR(255) NOT NULL,
    role            VARCHAR(20) DEFAULT 'admin',   -- admin | viewer
    active          BOOLEAN DEFAULT TRUE,
    created_at      TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX idx_tenant_users_email     ON tenant_users(email);
CREATE INDEX idx_tenant_users_tenant    ON tenant_users(tenant_id);

-- Agregar tenant_id a partes y pedidos para multi-tenancy
ALTER TABLE parts  ADD COLUMN IF NOT EXISTS tenant_id UUID REFERENCES tenants(id);
ALTER TABLE orders ADD COLUMN IF NOT EXISTS tenant_id UUID REFERENCES tenants(id);
ALTER TABLE sync_logs ADD COLUMN IF NOT EXISTS tenant_id UUID REFERENCES tenants(id);

CREATE INDEX idx_parts_tenant  ON parts(tenant_id);
CREATE INDEX idx_orders_tenant ON orders(tenant_id);

-- Trigger updated_at para tenants
CREATE TRIGGER trg_tenants_updated_at
    BEFORE UPDATE ON tenants
    FOR EACH ROW EXECUTE FUNCTION update_updated_at();
