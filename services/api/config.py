"""
AutoPartes Caribe — Configuración Central
Carga variables de entorno con validación via Pydantic Settings
"""
from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    # App
    app_env: str = "development"
    app_secret_key: str = "dev-secret-insecure"
    log_level: str = "INFO"

    # Base de datos
    database_url: str = "postgresql+asyncpg://admin:secret@db:5432/autopartes"

    # Redis
    redis_url: str = "redis://redis:6379/0"

    # Car-Part.com
    carpart_username: str = ""
    carpart_password: str = ""
    carpart_wsdl: str = "https://ws.car-part.com/CarPartWS?wsdl"

    # LKQ
    lkq_api_key: str = ""
    lkq_base_url: str = "https://api.lkqcorp.com/v1"

    # Shopify
    shopify_shop_url: str = ""
    shopify_access_token: str = ""
    shopify_webhook_secret: str = ""

    # IA — Gemini
    gemini_api_key: str = ""
    gemini_model: str = "gemini-1.5-pro"

    # WhatsApp
    whatsapp_token: str = ""
    whatsapp_phone_id: str = ""

    # Pagos
    stripe_secret_key: str = ""
    stripe_webhook_secret: str = ""

    # Logística
    dhl_api_key: str = ""
    fedex_api_key: str = ""


@lru_cache()
def get_settings() -> Settings:
    return Settings()
