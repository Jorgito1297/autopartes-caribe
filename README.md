# 🚗 AutoPartes Caribe — Sistema de Integración

Middleware de integración **Car-Part.com / LKQ → Shopify → Mercado Caribe**

---

## 🚀 Inicio Rápido

### 1. Clonar y configurar entorno
```bash
cp .env.example .env
# Edita .env con tus credenciales reales
```

### 2. Levantar todo con Docker
```bash
docker compose up --build
```

### 3. Verificar que funciona
```
API:        http://localhost:8000
Docs API:   http://localhost:8000/docs
Dashboard:  http://localhost:3000  (Grafana)
```

---

## 📁 Estructura del Proyecto

```
Emarket/
├── docker-compose.yml
├── .env.example
├── migrations/
│   └── init.sql              ← Esquema de base de datos
├── services/
│   ├── api/                  ← FastAPI (puerto 8000)
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── database.py
│   │   ├── models.py
│   │   ├── vin_search.py
│   │   └── routers/
│   │       ├── parts.py      ← GET /api/v1/parts
│   │       ├── orders.py     ← POST /api/v1/orders
│   │       ├── vin.py        ← GET /api/v1/vin/decode
│   │       ├── webhooks.py   ← POST /api/v1/webhooks/shopify/*
│   │       └── dashboard.py  ← GET /api/v1/dashboard/stats
│   ├── ingestion/
│   │   └── carpart_client.py ← Cliente SOAP Car-Part.com
│   └── enrichment/
│       └── enricher.py       ← Pipeline IA con Gemini
└── workers/
    └── ingestion_worker.py   ← Polling cada 15 min
```

---

## 🔌 APIs Disponibles

| Endpoint | Método | Descripción |
|---|---|---|
| `/health` | GET | Estado del sistema |
| `/api/v1/parts/` | GET | Lista inventario |
| `/api/v1/parts/search/` | GET | Búsqueda por nombre |
| `/api/v1/parts/{id}` | GET | Detalle de pieza |
| `/api/v1/vin/decode?vin=...` | GET | Decodifica VIN (NHTSA) |
| `/api/v1/vin/search-parts` | GET | Piezas compatibles por VIN |
| `/api/v1/orders/` | POST | Crear pedido |
| `/api/v1/orders/{id}` | GET | Estado + tracking |
| `/api/v1/webhooks/shopify/orders/create` | POST | Webhook Shopify |
| `/api/v1/dashboard/stats` | GET | KPIs del sistema |

---

## 🧩 Credenciales Necesarias

| Servicio | Cómo obtener |
|---|---|
| Car-Part.com WS | Contactar webservices@car-part.com |
| LKQ API | Partner program en lkqcorp.com |
| Gemini API | console.cloud.google.com |
| Shopify Token | Admin → Apps → Develop apps |
| Stripe | stripe.com (requiere LLC USA) |
| WhatsApp Business | developers.facebook.com |

---

## 📊 Categorías Prioritarias (Caribe)

| Código | Pieza | Demanda |
|---|---|---|
| `ENG` | Motores | Altísima |
| `TRANS` | Transmisiones | Alta |
| `HDL` | Headlights LED | Altísima |
| `ECU` | Módulos electrónicos | Muy alta |
| `STRG` | Suspensión/Steering | Alta |

**Vehículos TOP:** Toyota Corolla · Honda Civic · Toyota RAV4 · Hyundai Sonata · Kia Optima

---

## 🌐 Mercados Objetivo

| País | Código | Nota |
|---|---|---|
| República Dominicana | `DO` | Mercado principal |
| Puerto Rico | `PR` | Ya en USD, sin aduana |
| Jamaica | `JM` | Alta demanda Toyota |
| Trinidad y Tobago | `TT` | Mercado en crecimiento |

---

## 📦 Próximos Pasos

- [ ] Configurar credenciales en `.env`
- [ ] Integrar adaptador Shopify (publicar productos)
- [ ] Integrar LKQ dropship
- [ ] Configurar bot WhatsApp Business
- [ ] Conectar carriers Caribe (DHL, BM Cargo, Aeropaq)
- [ ] Lanzar campaña Instagram/TikTok dirigida a talleres
