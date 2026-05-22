"""AI router — recommendations, chatbot, call summarization, retention scoring."""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.core.database import get_db
from app.core.auth import get_current_user, CurrentUser
from app.core.mongo import sensor_readings_col
from app.models.farmer import Farmer
from app.schemas.ai import (
    ChatRequest, ChatResponse,
    RecommendationRequest, RecommendationResponse,
)
from app.services import ai_service

router = APIRouter(prefix="/api/v1/ai", tags=["ai"])


@router.post("/recommend", response_model=RecommendationResponse)
async def get_recommendation(
    body: RecommendationRequest,
    current_user: CurrentUser = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Get AI-powered soil/crop/fertilizer recommendations for a farmer."""
    result = await db.execute(
        select(Farmer).where(Farmer.id == body.farmer_id, Farmer.org_id == current_user.org_id)
    )
    farmer = result.scalar_one_or_none()
    if not farmer:
        raise HTTPException(status_code=404, detail={"code": "FARMER_NOT_FOUND", "message": "Farmer not found"})

    # Get latest sensor reading from MongoDB if not provided
    sensor_reading = body.sensor_reading
    if not sensor_reading:
        latest = await sensor_readings_col().find_one(
            {"farmer_id": body.farmer_id},
            sort=[("timestamp", -1)],
        )
        if latest:
            latest.pop("_id", None)
            sensor_reading = latest

    farmer_profile = {
        "full_name": farmer.full_name,
        "primary_crop": farmer.primary_crop,
        "soil_type": farmer.soil_type,
        "total_land_acres": farmer.total_land_acres,
    }

    recommendation = await ai_service.get_recommendation(
        db=db,
        farmer_id=body.farmer_id,
        farmer_profile=farmer_profile,
        sensor_reading=sensor_reading,
        language="en",
    )
    return recommendation


@router.post("/chat", response_model=ChatResponse)
async def chat(
    body: ChatRequest,
    current_user: CurrentUser = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Multilingual RAG chatbot — answers questions about farmers, soil, products."""
    farmer_profile = None
    if body.farmer_id:
        result = await db.execute(
            select(Farmer).where(Farmer.id == body.farmer_id, Farmer.org_id == current_user.org_id)
        )
        farmer = result.scalar_one_or_none()
        if farmer:
            farmer_profile = {
                "full_name": farmer.full_name,
                "primary_crop": farmer.primary_crop,
                "soil_type": farmer.soil_type,
            }

    response = await ai_service.chat(
        db=db,
        messages=[m.model_dump() for m in body.messages],
        farmer_id=body.farmer_id,
        farmer_profile=farmer_profile,
        language=body.language,
    )
    return response


@router.post("/summarize-call")
async def summarize_call(
    payload: dict,
    current_user: CurrentUser = Depends(get_current_user),
):
    """Summarize a telecalling transcript and extract structured data."""
    transcript = payload.get("transcript", "")
    language = payload.get("language", "en")
    if not transcript:
        raise HTTPException(status_code=400, detail={"code": "MISSING_TRANSCRIPT", "message": "Transcript is required"})
    result = await ai_service.summarize_call(transcript, language)
    return {"data": result}


@router.post("/score-retention")
async def score_retention(
    payload: dict,
    current_user: CurrentUser = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Score a farmer's churn risk."""
    farmer_id = payload.get("farmer_id")
    if not farmer_id:
        raise HTTPException(status_code=400, detail={"code": "MISSING_FARMER_ID", "message": "farmer_id is required"})

    result = await db.execute(
        select(Farmer).where(Farmer.id == farmer_id, Farmer.org_id == current_user.org_id)
    )
    farmer = result.scalar_one_or_none()
    if not farmer:
        raise HTTPException(status_code=404, detail={"code": "FARMER_NOT_FOUND", "message": "Farmer not found"})

    farmer_data = {
        "status": farmer.status,
        "last_purchase_days_ago": payload.get("last_purchase_days_ago"),
        "total_purchases": payload.get("total_purchases", 0),
        "recent_interactions": payload.get("recent_interactions", 0),
        "has_active_sensor": payload.get("has_active_sensor", False),
    }
    score = await ai_service.score_retention(farmer_data)
    return {"data": score}


@router.post("/embed-knowledge")
async def embed_knowledge(
    payload: dict,
    current_user: CurrentUser = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Add a document to the knowledge base with its embedding (super_admin only)."""
    current_user.require_permission("admin:all")
    from app.models.knowledge import KnowledgeBase
    from app.services.ai_service import embed as generate_embedding

    content = payload.get("content", "")
    title = payload.get("title", "")
    category = payload.get("category", "general")

    if not content or not title:
        raise HTTPException(status_code=400, detail={"code": "MISSING_FIELDS", "message": "title and content required"})

    embedding = await generate_embedding(f"{title} {content}")
    doc = KnowledgeBase(title=title, content=content, category=category, embedding=embedding)
    db.add(doc)
    await db.commit()
    return {"data": {"id": doc.id, "title": doc.title, "category": doc.category}}
