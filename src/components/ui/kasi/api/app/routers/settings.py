"""System settings router — master data (crops, soil types, statuses, units)."""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from pydantic import BaseModel

from app.core.database import get_db
from app.core.auth import require, CurrentUser
from app.core.redis import cache_delete_pattern, cache_get, cache_set, CACHE_TTL
from app.models.settings import SystemSetting

router = APIRouter(prefix="/api/v1/settings", tags=["settings"])

VALID_CATEGORIES = {"primary_crop", "soil_type", "farmer_status", "product_category", "product_unit"}


class SettingCreate(BaseModel):
    category: str
    name: str
    description: str | None = None
    color: str | None = None


class SettingUpdate(BaseModel):
    name: str | None = None
    description: str | None = None
    color: str | None = None
    is_active: bool | None = None


@router.get("/{category}")
async def list_settings(
    category: str,
    current_user: CurrentUser = Depends(require("admin:all")),
    db: AsyncSession = Depends(get_db),
):
    if category not in VALID_CATEGORIES:
        raise HTTPException(status_code=400, detail={"code": "INVALID_CATEGORY", "message": f"Valid: {VALID_CATEGORIES}"})

    cache_key = f"settings:{current_user.org_id}:{category}"
    cached = await cache_get(cache_key)
    if cached:
        return {"data": cached}

    result = await db.execute(
        select(SystemSetting).where(
            SystemSetting.org_id == current_user.org_id,
            SystemSetting.category == category,
        )
    )
    items = result.scalars().all()
    data = [{"id": s.id, "name": s.name, "description": s.description, "color": s.color, "is_active": s.is_active} for s in items]
    await cache_set(cache_key, data, CACHE_TTL["settings"])
    return {"data": data}


@router.post("", status_code=201)
async def create_setting(
    body: SettingCreate,
    current_user: CurrentUser = Depends(require("admin:all")),
    db: AsyncSession = Depends(get_db),
):
    if body.category not in VALID_CATEGORIES:
        raise HTTPException(status_code=400, detail={"code": "INVALID_CATEGORY", "message": f"Valid: {VALID_CATEGORIES}"})

    setting = SystemSetting(org_id=current_user.org_id, **body.model_dump())
    db.add(setting)
    await db.commit()
    await cache_delete_pattern(f"settings:{current_user.org_id}:*")
    return {"data": {"id": setting.id, "name": setting.name}}


@router.put("/{setting_id}")
async def update_setting(
    setting_id: str,
    body: SettingUpdate,
    current_user: CurrentUser = Depends(require("admin:all")),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(SystemSetting).where(SystemSetting.id == setting_id, SystemSetting.org_id == current_user.org_id)
    )
    setting = result.scalar_one_or_none()
    if not setting:
        raise HTTPException(status_code=404, detail={"code": "NOT_FOUND", "message": "Setting not found"})

    for field, value in body.model_dump(exclude_none=True).items():
        setattr(setting, field, value)

    await db.commit()
    await cache_delete_pattern(f"settings:{current_user.org_id}:*")
    return {"data": {"id": setting.id, "name": setting.name}}


@router.delete("/{setting_id}", status_code=204)
async def delete_setting(
    setting_id: str,
    current_user: CurrentUser = Depends(require("admin:all")),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(SystemSetting).where(SystemSetting.id == setting_id, SystemSetting.org_id == current_user.org_id)
    )
    setting = result.scalar_one_or_none()
    if not setting:
        raise HTTPException(status_code=404, detail={"code": "NOT_FOUND", "message": "Setting not found"})
    await db.delete(setting)
    await db.commit()
    await cache_delete_pattern(f"settings:{current_user.org_id}:*")
