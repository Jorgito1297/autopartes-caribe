"""
AutoPartes Caribe — Pipeline de Enriquecimiento con IA
Genera títulos SEO, descripciones y normaliza fitment usando Gemini
"""
import json
import structlog
import google.generativeai as genai
from config import get_settings

log = structlog.get_logger()
settings = get_settings()

# Configurar Gemini
if settings.gemini_api_key:
    genai.configure(api_key=settings.gemini_api_key)

MODEL = settings.gemini_model


# ─── Prompts ───────────────────────────────────────────────────────────────

SEO_TITLE_PROMPT = """Eres un experto en copywriting de autopartes para eBay Motors, Shopify y Google Shopping.
Genera un título de producto conciso y optimizado para SEO.

Reglas:
- Máximo 80 caracteres
- Formato: "[Año(s)] [Marca] [Modelo] [Nombre Pieza] OEM [Condición] [Millas]K"
- NO incluyas nombre del patio, códigos internos ni signos de puntuación extra
- Responde SOLO con el título, sin explicación

Datos:
- Código: {internal_code}
- Tipo: {part_type}
- Nombre original: {raw_name}
- Fitment: {fitment}
- Condición: {condition}
- Millas: {miles}
"""

DESCRIPTION_PROMPT = """Eres un experto en ventas de autopartes usadas para el mercado Caribe (RD, Puerto Rico, Jamaica).
Escribe una descripción de producto profesional y persuasiva.

Requisitos:
- 150-250 palabras
- Incluye: qué es la pieza, compatibilidad, condición, millas, ventaja de precio vs nueva
- Sección "Compatibilidad" con lista de vehículos
- Tono profesional, sin hipérboles
- Keywords naturales para SEO
- Responde en HTML válido para Shopify

Datos:
{part_data}
"""

FITMENT_NORMALIZE_PROMPT = """Analiza este texto de compatibilidad de vehículo y conviértelo a un array JSON estructurado.
Cada objeto debe tener: year (int), make (string), model (string), engine (string o null), trim (string o null).
Si hay rangos como "2015-2019", expande en años individuales.

Texto: "{raw_fitment}"

Responde SOLO con el JSON válido, sin explicación ni markdown.
"""


# ─── Funciones principales ─────────────────────────────────────────────────

async def generate_seo_title(part: dict) -> str:
    """Genera título SEO optimizado para la pieza."""
    fitment_summary = _fitment_summary(part.get("fitment", []))
    prompt = SEO_TITLE_PROMPT.format(
        internal_code=part.get("internal_sku", "N/A"),
        part_type=part.get("part_type_code", ""),
        raw_name=part.get("part_name_raw", ""),
        fitment=fitment_summary,
        condition=part.get("condition", "OEM"),
        miles=part.get("miles", "N/A"),
    )
    try:
        model = genai.GenerativeModel(MODEL)
        response = model.generate_content(prompt)
        title = response.text.strip()
        log.info("Título SEO generado", title=title)
        return title
    except Exception as e:
        log.error("Error generando título SEO", error=str(e))
        # Fallback: título básico
        return f"{fitment_summary} {part.get('part_name_raw', 'Auto Part')} OEM"


async def generate_description(part: dict) -> str:
    """Genera descripción HTML completa para la pieza."""
    prompt = DESCRIPTION_PROMPT.format(part_data=json.dumps(part, indent=2, default=str))
    try:
        model = genai.GenerativeModel(MODEL)
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        log.error("Error generando descripción", error=str(e))
        return f"<p>{part.get('part_name_raw', 'Auto part')} - {part.get('condition', 'OEM')} condition.</p>"


async def normalize_fitment(raw_fitment: str) -> list[dict]:
    """Convierte texto de fitment a JSON estructurado."""
    if not raw_fitment:
        return []
    prompt = FITMENT_NORMALIZE_PROMPT.format(raw_fitment=raw_fitment)
    try:
        model = genai.GenerativeModel(MODEL)
        response = model.generate_content(prompt)
        return json.loads(response.text.strip())
    except Exception as e:
        log.error("Error normalizando fitment", error=str(e), raw=raw_fitment)
        return []


async def enrich_part(part: dict) -> dict:
    """
    Orquestador: enriquece una pieza completa con IA.
    Retorna el dict actualizado con campos SEO.
    """
    log.info("Enriqueciendo pieza", source_id=part.get("source_id"))

    part["part_name_seo"] = await generate_seo_title(part)
    part["description_seo"] = await generate_description(part)

    # Normalizar fitment si viene como texto
    if isinstance(part.get("fitment"), str):
        part["fitment"] = await normalize_fitment(part["fitment"])

    part["ai_enriched"] = True
    return part


# ─── Helpers ───────────────────────────────────────────────────────────────

def _fitment_summary(fitment: list) -> str:
    """Genera resumen de compatibilidad para usar en prompts."""
    if not fitment:
        return "Universal"
    years = sorted(set(f["year"] for f in fitment if f.get("year")))
    makes = set(f["make"] for f in fitment if f.get("make"))
    models = set(f["model"] for f in fitment if f.get("model"))
    year_str = f"{min(years)}-{max(years)}" if len(years) > 1 else str(years[0]) if years else ""
    return f"{year_str} {' '.join(makes)} {' '.join(models)}".strip()
