
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from app.auth import decode_access_token

security = HTTPBearer(auto_error=False)


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    # Brak nagłówka Authorization
    if credentials is None:
        raise HTTPException(
            status_code=403,
            detail="Authorization header missing"
        )

    token = credentials.credentials

    payload = decode_access_token(token)

    # Nieprawidłowy lub wygasły token
    if payload is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )

    if not payload.get("sub"):
        raise HTTPException(
            status_code=401,
            detail="Invalid token payload"
        )

    return payload


def require_admin(
    user: dict = Depends(get_current_user)
):
    if "ROLE_ADMIN" not in user.get("roles", []):
        raise HTTPException(
            status_code=403,
            detail="Admin privileges required"
        )

    return user
