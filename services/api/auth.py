"""
AutoPartes Caribe SaaS — Autenticación JWT + Multi-tenancy
"""
from datetime import datetime, timedelta
from typing import Optional
import uuid

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError, jwt
from passlib.context import CryptContext
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from config import get_settings
from database import get_db
from models_saas import TenantUser, Tenant

settings = get_settings()

# ─── Configuración ────────────────────────────────────────────────
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24  # 24 horas

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
security = HTTPBearer()


# ─── Utilidades de contraseña ─────────────────────────────────────

def hash_password(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(plain: str, hashed: str) -> bool:
    return pwd_context.verify(plain, hashed)


# ─── JWT ──────────────────────────────────────────────────────────

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, settings.app_secret_key, algorithm=ALGORITHM)


def decode_token(token: str) -> dict:
    try:
        return jwt.decode(token, settings.app_secret_key, algorithms=[ALGORITHM])
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido o expirado",
            headers={"WWW-Authenticate": "Bearer"},
        )


# ─── Dependencies de FastAPI ──────────────────────────────────────

async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: AsyncSession = Depends(get_db),
) -> TenantUser:
    """Obtiene el usuario autenticado desde el JWT."""
    payload = decode_token(credentials.credentials)
    user_id = payload.get("sub")
    if not user_id:
        raise HTTPException(status_code=401, detail="Token inválido")

    user = await db.get(TenantUser, uuid.UUID(user_id))
    if not user or not user.active:
        raise HTTPException(status_code=401, detail="Usuario no encontrado o inactivo")
    return user


async def get_current_tenant(
    current_user: TenantUser = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> Tenant:
    """Obtiene el tenant del usuario autenticado."""
    tenant = await db.get(Tenant, current_user.tenant_id)
    if not tenant or not tenant.active:
        raise HTTPException(status_code=403, detail="Tenant inactivo o suspendido")
    return tenant


def require_plan(*plans: str):
    """Decorator para restringir endpoints por plan SaaS."""
    async def checker(tenant: Tenant = Depends(get_current_tenant)):
        if tenant.plan not in plans:
            raise HTTPException(
                status_code=403,
                detail=f"Esta función requiere plan: {', '.join(plans)}. Tu plan actual: {tenant.plan}"
            )
        return tenant
    return checker
