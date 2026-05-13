"""
AutoPartes Caribe — Cliente LKQ Drop Ship
Integración con LKQ Ordering API + FTP Invoice/Tracking
Contacto oficial: Fred McGhee — DropShip@LKQCorp.com
"""
import ftplib
import csv
import io
import httpx
import structlog
from tenacity import retry, stop_after_attempt, wait_exponential
from config import get_settings

log = structlog.get_logger()
settings = get_settings()


class LKQDropShipClient:
    """
    Cliente para LKQ Drop Ship Division.

    Ventajas del programa:
    - Sin setup fee ni mensualidad (¡GRATIS para el tenant!)
    - +90,000 partes aftermarket + 9 millones de partes salvage
    - API de órdenes: envío same-day si orden antes de 3pm local
    - Push de tracking via FTP
    - Flat rate shipping (archivo mensual con costos exactos)
    - 20 centros de distribución USA + 6 Canadá

    Para aplicar: DropShip@LKQCorp.com (Fred McGhee)
    Requisitos: sitio web automotriz activo + recursos IT para integración
    """

    BASE_URL = "https://api.lkqcorp.com/dropship/v1"

    def __init__(self, api_key: str, ftp_host: str = None, ftp_user: str = None, ftp_pass: str = None):
        self.api_key = api_key
        self.ftp_host = ftp_host
        self.ftp_user = ftp_user
        self.ftp_pass = ftp_pass
        self.headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        }

    # ─── Catálogo ─────────────────────────────────────────────────────────

    @retry(stop=stop_after_attempt(3), wait=wait_exponential(min=2, max=10))
    async def search_parts(
        self,
        year: int,
        make: str,
        model: str,
        part_type: str,
        part_category: str = "both",  # 'aftermarket' | 'salvage' | 'both'
        zip_code: str = "33101",      # Miami por defecto (HUB Caribe)
    ) -> list[dict]:
        """
        Busca piezas en el catálogo LKQ.
        - aftermarket: +90,000 partes colisión (luces, mirrors, fenders, bumpers)
        - salvage: +9M partes recicladas (motores, transmisiones, ejes)
        """
        async with httpx.AsyncClient(timeout=30) as client:
            resp = await client.get(
                f"{self.BASE_URL}/catalog/search",
                headers=self.headers,
                params={
                    "year": year,
                    "make": make,
                    "model": model,
                    "part_type": part_type,
                    "category": part_category,
                    "ship_to_zip": zip_code,
                }
            )
            resp.raise_for_status()
            data = resp.json()
            return self._normalize_parts(data.get("parts", []))

    @retry(stop=stop_after_attempt(3), wait=wait_exponential(min=2, max=10))
    async def get_part_availability(self, lkq_part_id: str, ship_to_zip: str = "33101") -> dict:
        """
        Verifica disponibilidad en tiempo real.
        LKQ selecciona automáticamente el almacén más cercano al destino.
        """
        async with httpx.AsyncClient(timeout=15) as client:
            resp = await client.get(
                f"{self.BASE_URL}/catalog/availability/{lkq_part_id}",
                headers=self.headers,
                params={"ship_to_zip": ship_to_zip}
            )
            resp.raise_for_status()
            return resp.json()

    # ─── Órdenes ──────────────────────────────────────────────────────────

    @retry(stop=stop_after_attempt(3), wait=wait_exponential(min=2, max=10))
    async def place_order(self, order: dict) -> dict:
        """
        Envía orden a LKQ via Ordering API.

        IMPORTANTE: Si la orden llega antes de las 3pm hora local del almacén,
        se envía el mismo día. LKQ selecciona automáticamente el almacén
        más cercano a la dirección de envío.

        order = {
            "lkq_part_id": "...",
            "quantity": 1,
            "ship_to": {
                "name": "...",
                "address1": "...",
                "city": "...",
                "state": "...",
                "zip": "...",
                "country": "US",  # debe ser USA o Canadá (requisito LKQ)
                "phone": "..."
            },
            "po_number": "...",   # tu número de orden interno
            "notes": "..."
        }

        NOTA CARIBE: LKQ entrega a USA/Canadá. Para el Caribe,
        usar dirección del freight forwarder en Miami como destino.
        El freight forwarder consolida y envía al Caribe.
        """
        async with httpx.AsyncClient(timeout=30) as client:
            resp = await client.post(
                f"{self.BASE_URL}/orders",
                headers=self.headers,
                json=order
            )
            resp.raise_for_status()
            result = resp.json()
            log.info("Orden LKQ creada", lkq_order_id=result.get("order_id"), po=order.get("po_number"))
            return result

    # ─── FTP: Tracking y Facturas ─────────────────────────────────────────

    def pull_tracking_from_ftp(self) -> list[dict]:
        """
        LKQ hace PUSH de tracking e invoices a tu servidor FTP.
        Este método lee esos archivos para actualizar las órdenes.

        LKQ empuja: número de tracking, carrier, factura PDF.
        """
        if not self.ftp_host:
            log.warning("FTP no configurado para LKQ tracking push")
            return []

        tracking_records = []
        try:
            with ftplib.FTP(self.ftp_host) as ftp:
                ftp.login(self.ftp_user, self.ftp_pass)
                ftp.cwd("/lkq/tracking/")

                files = ftp.nlst()
                for filename in files:
                    if filename.endswith(".csv"):
                        data = io.BytesIO()
                        ftp.retrbinary(f"RETR {filename}", data.write)
                        data.seek(0)
                        reader = csv.DictReader(io.StringIO(data.read().decode("utf-8")))
                        for row in reader:
                            tracking_records.append({
                                "po_number": row.get("PO_NUMBER"),
                                "lkq_order_id": row.get("LKQ_ORDER_ID"),
                                "tracking_number": row.get("TRACKING_NUMBER"),
                                "carrier": row.get("CARRIER"),
                                "shipped_at": row.get("SHIP_DATE"),
                                "invoice_url": row.get("INVOICE_URL"),
                            })

            log.info(f"LKQ FTP: {len(tracking_records)} registros de tracking descargados")
        except Exception as e:
            log.error("Error leyendo FTP LKQ", error=str(e))

        return tracking_records

    async def get_shipping_rates(self, part_id: str, ship_to_zip: str) -> dict:
        """
        LKQ ofrece FLAT RATE shipping.
        Cada mes envían archivo con costos exactos por pieza y dimensiones de caja.
        Este endpoint retorna el costo de envío para una pieza específica.
        """
        async with httpx.AsyncClient(timeout=15) as client:
            resp = await client.get(
                f"{self.BASE_URL}/shipping/rates",
                headers=self.headers,
                params={"part_id": part_id, "ship_to_zip": ship_to_zip}
            )
            resp.raise_for_status()
            return resp.json()

    # ─── Normalizador ─────────────────────────────────────────────────────

    def _normalize_parts(self, raw_parts: list) -> list[dict]:
        """Normaliza partes LKQ al esquema interno."""
        normalized = []
        for p in raw_parts:
            normalized.append({
                "source": "lkq",
                "source_id": str(p.get("partId", "")),
                "part_type_code": p.get("partType", ""),
                "part_name_raw": p.get("partDescription", ""),
                "condition": "OEM" if p.get("category") == "salvage" else "Aftermarket",
                "grade": p.get("grade", "A"),  # LKQ solo vende grado A en online
                "price_usd": float(p.get("price", 0)),
                "quantity": int(p.get("qtyAvailable", 0)),
                "fitment": [{
                    "year": p.get("year"),
                    "make": p.get("make"),
                    "model": p.get("model"),
                    "engine": p.get("engine"),
                    "trim": p.get("trim"),
                }],
                "photos": [{"url": u, "alt_text": "", "source": "lkq"} for u in p.get("images", [])],
                "lkq_capa_certified": p.get("capaCertified", False),  # CAPA certified parts
                "lkq_category": p.get("category"),  # aftermarket | salvage
                "shipping_flat_rate": p.get("flatRateShipping"),
            })
        return normalized


# ─── Estrategia Caribe con LKQ Drop Ship ──────────────────────────────────
"""
FLUJO COMPLETO PARA EL CARIBE:

1. LKQ entrega SOLO a USA/Canadá (requisito del programa)
2. Para llegar al Caribe usamos freight forwarder en Miami:

   Cliente RD/PR/Jamaica ordena en tu tienda
         ↓
   Tu sistema envía orden a LKQ API
   (dirección destino = tu freight forwarder en Miami)
         ↓
   LKQ despacha en 48h a Miami (flat rate)
         ↓
   Freight forwarder en Miami consolida
         ↓
   Envío marítimo/aéreo al Caribe (BM Cargo, Aeropaq, EPS)
         ↓
   Cliente recibe en 5-10 días hábiles

BENEFICIO: LKQ absorbe el costo de envío USA interno (flat rate).
Tu solo pagas el tramo Miami → Caribe.

PROVEEDORES FREIGHT FORWARDER MIAMI RECOMENDADOS:
- Total Freight International (totalfreight.com)
- Crowley Caribbean Services
- SEABOARD Marine
- King Ocean Services
"""
