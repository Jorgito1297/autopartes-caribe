"""
AutoPartes Caribe — Router: VIN Search
"""
from fastapi import APIRouter, Query
from vin_search import decode_vin

router = APIRouter()


@router.get("/decode")
async def decodificar_vin(vin: str = Query(..., min_length=17, max_length=17)):
    """
    Decodifica un VIN usando NHTSA (gratuito).
    Retorna: Año, Marca, Modelo, Motor, Trim.
    """
    return await decode_vin(vin)


@router.get("/search-parts")
async def buscar_piezas_por_vin(
    vin: str = Query(..., min_length=17, max_length=17),
    part_type: str = Query(..., description="Tipo de pieza (ej: ENG, TRANS, HDL)"),
):
    """
    Busca piezas compatibles a partir del VIN del vehículo del cliente.
    Paso 1: Decodifica VIN → Paso 2: Busca en inventario.
    """
    vehicle = await decode_vin(vin)
    if "error" in vehicle:
        return vehicle

    # TODO: Conectar con CarPartClient.search_inventory usando los datos del vehículo
    return {
        "vin": vin,
        "vehicle": vehicle,
        "part_type_searched": part_type,
        "message": "Conectar con CarPartClient para búsqueda real",
        "fitment_query": {
            "year": vehicle.get("year"),
            "make": vehicle.get("make"),
            "model": vehicle.get("model"),
            "engine": vehicle.get("engine"),
        }
    }
