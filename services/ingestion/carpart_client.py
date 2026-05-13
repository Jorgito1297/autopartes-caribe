"""
AutoPartes Caribe — Cliente Car-Part.com
SOAP/XML via zeep con reintentos automáticos
"""
import hashlib
import json
from typing import Optional
import httpx
from zeep import Client
from zeep.transports import Transport
from tenacity import retry, stop_after_attempt, wait_exponential
import structlog

log = structlog.get_logger()


class CarPartClient:
    """
    Cliente oficial para los Web Services de Car-Part.com
    Contactar: webservices@car-part.com para obtener credenciales
    """
    WSDL_URL = "https://ws.car-part.com/CarPartWS?wsdl"

    def __init__(self, username: str, password: str, wsdl_url: str = None):
        self.username = username
        self.password = password
        transport = Transport(session=httpx.Client(verify=True, timeout=30))
        self.client = Client(wsdl_url or self.WSDL_URL, transport=transport)
        log.info("CarPartClient inicializado", wsdl=wsdl_url or self.WSDL_URL)

    def _auth(self) -> dict:
        return {"Username": self.username, "Password": self.password}

    @retry(stop=stop_after_attempt(3), wait=wait_exponential(min=2, max=10))
    def search_inventory(
        self,
        part_type: str,
        year: int,
        make: str,
        model: str,
        zip_code: str,
        radius: int = 200,
        condition: str = "OEM"
    ) -> list[dict]:
        """
        Busca piezas por tipo, año, marca, modelo y código postal.
        Retorna lista normalizada de piezas encontradas.
        """
        try:
            result = self.client.service.SearchInventory(
                _soapheaders=self._auth(),
                PartType=part_type,
                Year=year,
                Make=make,
                Model=model,
                ZipCode=zip_code,
                Radius=radius,
                Condition=condition,
            )
            return self._normalize_search_results(result)
        except Exception as e:
            log.error("Error buscando inventario CarPart", error=str(e),
                      part_type=part_type, year=year, make=make, model=model)
            raise

    @retry(stop=stop_after_attempt(3), wait=wait_exponential(min=2, max=10))
    def get_part_details(self, part_id: str) -> Optional[dict]:
        """Obtiene detalles completos de una pieza por su ID."""
        try:
            result = self.client.service.GetPartDetails(
                _soapheaders=self._auth(),
                PartID=part_id,
            )
            return self._normalize_part_detail(result)
        except Exception as e:
            log.error("Error obteniendo detalle CarPart", error=str(e), part_id=part_id)
            raise

    @retry(stop=stop_after_attempt(3), wait=wait_exponential(min=2, max=10))
    def check_availability(self, part_id: str) -> dict:
        """Verifica disponibilidad en tiempo real (stock + precio actual)."""
        try:
            result = self.client.service.CheckAvailability(
                _soapheaders=self._auth(),
                PartID=part_id,
            )
            return {"available": result.Available, "quantity": result.Quantity, "price": result.Price}
        except Exception as e:
            log.error("Error verificando disponibilidad", error=str(e), part_id=part_id)
            raise

    # ─── Normalizadores ──────────────────────────────────────────────────

    def _normalize_search_results(self, raw) -> list[dict]:
        """Convierte respuesta SOAP a lista de dicts normalizados."""
        parts = []
        items = raw.Parts.Part if hasattr(raw, "Parts") else []
        for item in (items if isinstance(items, list) else [items]):
            parts.append({
                "source": "carpart",
                "source_id": str(item.PartID),
                "part_type_code": getattr(item, "PartType", None),
                "part_name_raw": getattr(item, "PartName", None),
                "condition": getattr(item, "Condition", None),
                "grade": getattr(item, "Grade", None),
                "miles": int(item.Miles) if hasattr(item, "Miles") and item.Miles else None,
                "price_usd": float(item.Price) if hasattr(item, "Price") and item.Price else None,
                "quantity": int(item.Quantity) if hasattr(item, "Quantity") else 1,
                "fitment": self._parse_fitment(item),
                "photos": self._parse_photos(item),
                "yard": {
                    "source": "carpart",
                    "name": getattr(item, "YardName", None),
                    "zip_code": getattr(item, "YardZip", None),
                    "state": getattr(item, "YardState", None),
                    "phone": getattr(item, "YardPhone", None),
                },
            })
        return parts

    def _normalize_part_detail(self, raw) -> dict:
        """Normaliza detalle completo de pieza."""
        return {
            "source": "carpart",
            "source_id": str(raw.PartID),
            "part_type_code": getattr(raw, "PartType", None),
            "part_name_raw": getattr(raw, "PartName", None),
            "description_raw": getattr(raw, "Description", None),
            "condition": getattr(raw, "Condition", None),
            "grade": getattr(raw, "Grade", None),
            "miles": int(raw.Miles) if hasattr(raw, "Miles") and raw.Miles else None,
            "price_usd": float(raw.Price) if hasattr(raw, "Price") and raw.Price else None,
            "fitment": self._parse_fitment(raw),
            "photos": self._parse_photos(raw),
        }

    def _parse_fitment(self, item) -> list[dict]:
        """Extrae compatibilidad de vehículo Year/Make/Model."""
        fitment = []
        if hasattr(item, "Interchange") and item.Interchange:
            for ic in (item.Interchange if isinstance(item.Interchange, list) else [item.Interchange]):
                fitment.append({
                    "year": int(ic.Year) if hasattr(ic, "Year") else None,
                    "make": getattr(ic, "Make", None),
                    "model": getattr(ic, "Model", None),
                    "engine": getattr(ic, "Engine", None),
                    "trim": getattr(ic, "Trim", None),
                })
        return fitment

    def _parse_photos(self, item) -> list[dict]:
        """Extrae URLs de fotos."""
        photos = []
        if hasattr(item, "Photos") and item.Photos:
            for p in (item.Photos.Photo if isinstance(item.Photos.Photo, list) else [item.Photos.Photo]):
                photos.append({"url": getattr(p, "URL", None), "alt_text": "", "source": "carpart"})
        return photos

    @staticmethod
    def hash_part(part: dict) -> str:
        """Hash SHA256 para detectar cambios en la pieza (dedup Redis)."""
        key = json.dumps({
            "price": part.get("price_usd"),
            "quantity": part.get("quantity"),
            "condition": part.get("condition"),
        }, sort_keys=True)
        return hashlib.sha256(key.encode()).hexdigest()
