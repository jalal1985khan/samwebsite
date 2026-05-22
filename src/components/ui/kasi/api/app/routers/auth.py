"""Auth router — Supabase handles the heavy lifting, we sync user to our DB."""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from pydantic import BaseModel

from app.core.database import get_db
from app.core.auth import get_current_user, CurrentUser
from app.models.user import User

router = APIRouter(prefix="/api/v1/auth", tags=["auth"])


class SyncUserRequest(BaseModel):
    full_name: str
    role: str
    org_id: str
    village_id: str | None = None
    panchayat_id: str | None = None
    taluk_id: str | None = None
    district_id: str | None = None
    state_id: str | None = None
    language_preference: str = "en"


@router.post("/sync-user", status_code=201)
async def sync_user(
    body: SyncUserRequest,
    current_user: CurrentUser = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Called after Supabase login to sync user profile into our Postgres DB."""
    result = await db.execute(
        select(User).where(User.supabase_uid == current_user.id)
    )
    user = result.scalar_one_or_none()

    if user is None:
        user = User(
            supabase_uid=current_user.id,
            email=current_user.email,
            org_id=body.org_id,
            full_name=body.full_name,
            role=body.role,
            village_id=body.village_id,
            panchayat_id=body.panchayat_id,
            taluk_id=body.taluk_id,
            district_id=body.district_id,
            state_id=body.state_id,
            language_preference=body.language_preference,
        )
        db.add(user)
    else:
        user.full_name = body.full_name
        user.language_preference = body.language_preference

    await db.commit()
    return {"message": "User synced", "user_id": user.id}


@router.get("/me")
async def get_me(
    current_user: CurrentUser = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Return current user profile."""
    result = await db.execute(
        select(User).where(User.supabase_uid == current_user.id)
    )
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=404, detail={"code": "USER_NOT_FOUND", "message": "User not found"})

    return {
        "data": {
            "id": user.id,
            "email": user.email,
            "full_name": user.full_name,
            "role": user.role,
            "org_id": user.org_id,
            "language_preference": user.language_preference,
            "permissions": current_user.permissions,
        }
    }
