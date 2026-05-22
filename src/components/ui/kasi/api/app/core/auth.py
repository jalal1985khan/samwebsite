"""Supabase JWT verification + RBAC dependency."""
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import JWTError, jwt
from app.core.config import get_settings

settings = get_settings()
bearer_scheme = HTTPBearer()

ROLE_PERMISSIONS: dict[str, list[str]] = {
    "super_admin": ["*"],
    "state_head": ["farmer:read", "farmer:export", "product:read", "kpi:read", "audit:read"],
    "district_head": ["farmer:read", "farmer:write", "farmer:export", "product:read", "kpi:read"],
    "taluk_head": ["farmer:read", "farmer:write", "product:read", "kpi:read", "interaction:write"],
    "panchayat_head": ["farmer:read", "farmer:write", "farmer:delete", "product:read", "kpi:read"],
    "village_staff": ["farmer:read", "farmer:write", "product:read", "interaction:write"],
    "hr": ["user:read", "user:manage", "kpi:read"],
    "admin": ["farmer:read", "product:read", "asset:manage", "inventory:manage", "kpi:read", "audit:read"],
    "accounts": ["farmer:read", "product:read", "invoice:manage", "kpi:read", "audit:read"],
    "rd": ["farmer:read", "product:read", "sample:manage", "trial:manage", "kpi:read"],
    "marketing": ["farmer:read", "product:read", "campaign:manage", "lead:manage", "kpi:read"],
    "telecalling": ["farmer:read", "lead:read", "call:manage", "interaction:write", "kpi:read"],
    "retailer": ["farmer:read", "product:read", "stock:manage", "sale:manage", "kpi:read"],
}


class CurrentUser:
    def __init__(self, payload: dict):
        self.id: str = payload.get("sub", "")
        self.email: str = payload.get("email", "")
        self.role: str = payload.get("user_metadata", {}).get("role", "village_staff")
        self.org_id: str = payload.get("user_metadata", {}).get("org_id", "")
        self.permissions: list[str] = ROLE_PERMISSIONS.get(self.role, [])

    def has_permission(self, permission: str) -> bool:
        if "*" in self.permissions:
            return True
        return permission in self.permissions

    def require_permission(self, permission: str) -> None:
        if not self.has_permission(permission):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail={"code": "PERMISSION_DENIED", "message": f"Missing permission: {permission}"},
            )


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
) -> CurrentUser:
    token = credentials.credentials
    try:
        payload = jwt.decode(
            token,
            settings.SUPABASE_JWT_SECRET,
            algorithms=["HS256"],
            options={"verify_aud": False},
        )
        return CurrentUser(payload)
    except JWTError as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={"code": "INVALID_TOKEN", "message": "Token is invalid or expired"},
        ) from exc


def require(permission: str):
    """Dependency factory: require a specific permission."""
    async def _check(user: CurrentUser = Depends(get_current_user)) -> CurrentUser:
        user.require_permission(permission)
        return user
    return _check
