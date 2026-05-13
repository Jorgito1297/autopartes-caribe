"""
AutoPartes Caribe — VIN Search
Decodifica VIN usando la API gratuita de NHTSA y busca piezas compatibles
"""
import httpx
import structlog
from typing import Optional

log = structlog.get_logger()

NHTSA_URL = "https://vpic.nhtsa.dot.gov/api/vehicles/DecodeVin/{vin}?format=json"


async def decode_vin(vin: str) -> Optional[dict]:
    """
    Decodifica un VIN usando la API pública de NHTSA (gratuita, sin límite).
    Retorna: year, make, model, engine, trim
    """
    vin = vin.strip().upper()
    if len(vin) != 17:
        return {"error": "VIN debe tener exactamente 17 caracteres"}

    try:
        async with httpx.AsyncClient(timeout=10) as client:
            resp = await client.get(NHTSA_URL.format(vin=vin))
            resp.raise_for_status()
            data = resp.json()

        results = {r["Variable"]: r["Value"] for r in data.get("Results", []) if r.get("Value")}

        decoded = {
            "vin": vin,
            "year": results.get("Model Year"),
            "make": results.get("Make"),
            "model": results.get("Model"),
            "trim": results.get("Trim"),
            "engine": results.get("Displacement (L)"),
            "body_type": results.get("Body Class"),
            "drive_type": results.get("Drive Type"),
            "fuel_type": results.get("Fuel Type - Primary"),
            "country": results.get("Plant Country"),
        }
        log.info("VIN decodificado", vin=vin, make=decoded["make"], model=decoded["model"])
        return decoded

    except Exception as e:
        log.error("Error decodificando VIN", vin=vin, error=str(e))
        return {"error": str(e)}
