from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, or_

from app.core.database import get_db
from app.core.auth import get_current_user, require, CurrentUser
from app.core.redis import cache_get, cache_set, cache_delete_pattern, CACHE_TTL
from app.models.farmer import Farmer
from app.schemas.farmer import FarmerCreate, FarmerUpdate, FarmerResponse, FarmerListResponse
from app.services.ai_service import embed

router = APIRouter(prefix="/api/v1/farmers", tags=["farmers"])


@router.get("", response_model=FarmerListResponse)
async def list_farmers(
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
    search: str | None = None,
    status: str | None = None,
    village_id: str | None = None,
    current_user: CurrentUser = Depends(require("farmer:read")),
    db: AsyncSession = Depends(get_db),
):
    cache_key = f"farmers:{current_user.org_id}:{page}:{limit}:{search}:{status}:{village_id}"
    cached = await cache_get(cache_key)
    if cached:
        return cached

    query = select(Farmer).where(Farmer.org_id == current_user.org_id)

    if search:
        query = query.where(
            or_(Farmer.full_name.ilike(f"%{search}%"), Farmer.phone.ilike(f"%{search}%"))
        )
    if status:
        query = query.where(Farmer.status == status)
    if village_id:
        query = query.where(Farmer.village_id == village_id)

    total_result = await db.execute(select(func.count()).select_from(query.subquery()))
    total = total_result.scalar_one()

    query = query.offset((page - 1) * limit).limit(limit)
    result = await db.execute(query)
    farmers = result.scalars().all()

    response = {
        "data": [FarmerResponse.model_validate(f).model_dump() for f in farmers],
        "pagination": {"page": page, "limit": limit, "total": total},
    }
    await cache_set(cache_key, response, CACHE_TTL["farmer_list"])
    return response


@router.post("", status_code=201)
async def create_farmer(
    body: FarmerCreate,
    current_user: CurrentUser = Depends(require("farmer:write")),
    db: AsyncSession = Depends(get_db),
):
    farmer = Farmer(
        org_id=current_user.org_id,
        onboarded_by=current_user.id,
        **body.model_dump(),
    )
    # Generate embedding for RAG
    embed_text = f"{body.full_name} {body.primary_crop or ''} {body.soil_type or ''} {body.village_id}"
    farmer.embedding = await embed(embed_text)

    db.add(farmer)
    await db.commit()
    await db.refresh(farmer)
    await cache_delete_pattern(f"farmers:{current_user.org_id}:*")
    return {"data": FarmerResponse.model_validate(farmer).model_dump()}


@router.get("/{farmer_id}")
async def get_farmer(
    farmer_id: str,
    current_user: CurrentUser = Depends(require("farmer:read")),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(Farmer).where(Farmer.id == farmer_id, Farmer.org_id == current_user.org_id)
    )
    farmer = result.scalar_one_or_none()
    if not farmer:
        raise HTTPException(status_code=404, detail={"code": "FARMER_NOT_FOUND", "message": "Farmer not found"})
    return {"data": FarmerResponse.model_validate(farmer).model_dump()}


@router.put("/{farmer_id}")
async def update_farmer(
    farmer_id: str,
    body: FarmerUpdate,
    current_user: CurrentUser = Depends(require("farmer:write")),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(Farmer).where(Farmer.id == farmer_id, Farmer.org_id == current_user.org_id)
    )
    farmer = result.scalar_one_or_none()
    if not farmer:
        raise HTTPException(status_code=404, detail={"code": "FARMER_NOT_FOUND", "message": "Farmer not found"})

    for field, value in body.model_dump(exclude_none=True).items():
        setattr(farmer, field, value)

    # Re-embed on update
    embed_text = f"{farmer.full_name} {farmer.primary_crop or ''} {farmer.soil_type or ''}"
    farmer.embedding = await embed(embed_text)

    await db.commit()
    await cache_delete_pattern(f"farmers:{current_user.org_id}:*")
    return {"data": FarmerResponse.model_validate(farmer).model_dump()}


@router.delete("/{farmer_id}", status_code=204)
async def delete_farmer(
    farmer_id: str,
    current_user: CurrentUser = Depends(require("farmer:delete")),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(Farmer).where(Farmer.id == farmer_id, Farmer.org_id == current_user.org_id)
    )
    farmer = result.scalar_one_or_none()
    if not farmer:
        raise HTTPException(status_code=404, detail={"code": "FARMER_NOT_FOUND", "message": "Farmer not found"})
    await db.delete(farmer)
    await db.commit()
    await cache_delete_pattern(f"farmers:{current_user.org_id}:*")
