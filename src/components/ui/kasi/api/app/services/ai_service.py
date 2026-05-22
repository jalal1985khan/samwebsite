"""
Core AI service — Gemini + LangChain + pgvector RAG.

Capabilities:
  1. embed()              — generate 768-dim embeddings via Gemini
  2. semantic_search()    — find similar docs in pgvector
  3. get_recommendation() — soil/crop/fertilizer advice from sensor data
  4. chat()               — multilingual RAG chatbot
  5. summarize_call()     — telecalling call summarization
  6. score_retention()    — farmer churn risk scoring
"""
from __future__ import annotations

import json
import logging
from typing import Any

import google.generativeai as genai
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain.schema import HumanMessage, SystemMessage
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import get_settings
from app.core.mongo import ai_logs_col
from app.core.redis import cache_get, cache_set, CACHE_TTL

logger = logging.getLogger(__name__)
settings = get_settings()

# ─── Gemini client setup ──────────────────────────────
genai.configure(api_key=settings.GEMINI_API_KEY)

_llm_flash: ChatGoogleGenerativeAI | None = None
_llm_pro: ChatGoogleGenerativeAI | None = None
_embeddings: GoogleGenerativeAIEmbeddings | None = None


def get_llm(pro: bool = False) -> ChatGoogleGenerativeAI:
    global _llm_flash, _llm_pro
    if pro:
        if _llm_pro is None:
            _llm_pro = ChatGoogleGenerativeAI(
                model=settings.GEMINI_PRO_MODEL,
                google_api_key=settings.GEMINI_API_KEY,
                temperature=0.3,
            )
        return _llm_pro
    if _llm_flash is None:
        _llm_flash = ChatGoogleGenerativeAI(
            model=settings.GEMINI_MODEL,
            google_api_key=settings.GEMINI_API_KEY,
            temperature=0.4,
        )
    return _llm_flash


def get_embeddings() -> GoogleGenerativeAIEmbeddings:
    global _embeddings
    if _embeddings is None:
        _embeddings = GoogleGenerativeAIEmbeddings(
            model=settings.GEMINI_EMBEDDING_MODEL,
            google_api_key=settings.GEMINI_API_KEY,
        )
    return _embeddings


# ─── 1. Embed text ────────────────────────────────────

async def embed(text: str) -> list[float]:
    """Generate 768-dim embedding using Gemini text-embedding-004."""
    emb = get_embeddings()
    return await emb.aembed_query(text)


# ─── 2. Semantic search in pgvector ──────────────────

async def semantic_search(
    db: AsyncSession,
    query: str,
    table: str = "knowledge_base",
    top_k: int = 5,
    category: str | None = None,
) -> list[dict]:
    """Find top-k most similar documents using cosine similarity."""
    query_embedding = await embed(query)
    embedding_str = f"[{','.join(map(str, query_embedding))}]"

    where_clause = f"WHERE category = '{category}'" if category else ""
    sql = text(f"""
        SELECT id, title, content, category, source,
               1 - (embedding <=> '{embedding_str}'::vector) AS similarity
        FROM {table}
        {where_clause}
        ORDER BY embedding <=> '{embedding_str}'::vector
        LIMIT :top_k
    """)
    result = await db.execute(sql, {"top_k": top_k})
    rows = result.fetchall()
    return [dict(row._mapping) for row in rows]


# ─── 3. Soil/Crop Recommendation ─────────────────────

SYSTEM_RECOMMENDATION = """You are an expert agronomist AI assistant for Dhatu CRM, 
an AI-powered bio-fertilizer CRM serving farmers in Karnataka, India.

Your role:
- Analyze soil sensor data (moisture, temperature, humidity, EC, pH, NPK)
- Provide specific, actionable recommendations for the farmer's crop
- Suggest Dhatu bio-fertilizer products when appropriate
- Be concise, practical, and farmer-friendly
- Always explain WHY you're making each recommendation

Respond in the language specified. Keep recommendations numbered and clear."""


async def get_recommendation(
    db: AsyncSession,
    farmer_id: str,
    farmer_profile: dict,
    sensor_reading: dict | None = None,
    language: str = "en",
) -> dict:
    """Generate soil/crop/fertilizer recommendations using RAG."""
    cache_key = f"ai:rec:{farmer_id}:{language}"
    cached = await cache_get(cache_key)
    if cached:
        return cached

    # Build context from farmer profile + sensor data
    context_parts = [
        f"Farmer: {farmer_profile.get('full_name')}",
        f"Primary Crop: {farmer_profile.get('primary_crop', 'Unknown')}",
        f"Soil Type: {farmer_profile.get('soil_type', 'Unknown')}",
        f"Land: {farmer_profile.get('total_land_acres', 'Unknown')} acres",
    ]

    if sensor_reading:
        context_parts += [
            f"\nLatest Soil Sensor Reading:",
            f"  Moisture: {sensor_reading.get('soil_moisture')}%",
            f"  Temperature: {sensor_reading.get('temperature')}°C",
            f"  Humidity: {sensor_reading.get('humidity')}%",
            f"  EC: {sensor_reading.get('ec')} dS/m",
            f"  pH: {sensor_reading.get('ph')}",
            f"  Nitrogen (N): {sensor_reading.get('nitrogen')} mg/kg",
            f"  Phosphorus (P): {sensor_reading.get('phosphorus')} mg/kg",
            f"  Potassium (K): {sensor_reading.get('potassium')} mg/kg",
        ]

    farmer_context = "\n".join(context_parts)

    # RAG: retrieve relevant knowledge
    query = f"{farmer_profile.get('primary_crop')} {farmer_profile.get('soil_type')} soil recommendations"
    knowledge_docs = await semantic_search(db, query, top_k=3)
    knowledge_context = "\n\n".join(
        [f"[{d['title']}]: {d['content'][:500]}" for d in knowledge_docs]
    )

    lang_instruction = {
        "en": "Respond in English.",
        "kn": "ಕನ್ನಡದಲ್ಲಿ ಉತ್ತರಿಸಿ (Respond in Kannada).",
        "hi": "हिंदी में जवाब दें (Respond in Hindi).",
        "ta": "தமிழில் பதிலளிக்கவும் (Respond in Tamil).",
        "te": "తెలుగులో సమాధానం ఇవ్వండి (Respond in Telugu).",
    }.get(language, "Respond in English.")

    prompt = f"""
{farmer_context}

Relevant Knowledge Base:
{knowledge_context}

{lang_instruction}

Provide 3-5 specific recommendations for this farmer based on their soil data and crop.
Format as JSON with this structure:
{{
  "recommendations": [
    {{"priority": 1, "type": "irrigation|fertilizer|pest|general", "title": "...", "action": "...", "reason": "..."}}
  ],
  "soil_health_score": 0-100,
  "summary": "one sentence overall assessment"
}}
"""

    llm = get_llm()
    response = await llm.ainvoke([
        SystemMessage(content=SYSTEM_RECOMMENDATION),
        HumanMessage(content=prompt),
    ])

    try:
        # Extract JSON from response
        content = response.content
        start = content.find("{")
        end = content.rfind("}") + 1
        result = json.loads(content[start:end])
    except (json.JSONDecodeError, ValueError):
        result = {
            "recommendations": [{"priority": 1, "type": "general", "title": "Analysis Complete", "action": response.content, "reason": "Based on your soil data"}],
            "soil_health_score": None,
            "summary": "Recommendations generated",
        }

    result["farmer_id"] = farmer_id
    result["language"] = language

    # Cache for 30 min
    await cache_set(cache_key, result, CACHE_TTL["ai_recommendation"])

    # Log to MongoDB
    await ai_logs_col().insert_one({
        "type": "recommendation",
        "farmer_id": farmer_id,
        "language": language,
        "sensor_data": sensor_reading,
        "result": result,
    })

    return result


# ─── 4. Multilingual RAG Chatbot ─────────────────────

SYSTEM_CHAT = """You are Dhatu AI, an intelligent assistant for Dhatu CRM — 
an AI-powered bio-fertilizer platform serving farmers in Karnataka, India.

You help:
- Field staff answer farmer questions about soil health and products
- Farmers understand their soil sensor readings
- Agents get quick answers about crop management

You have access to:
- Farmer's profile and history (when provided)
- Dhatu's knowledge base on agronomy, soil science, and products
- Soil sensor readings

Be helpful, concise, and practical. Always respond in the language the user writes in.
If you don't know something, say so clearly."""


async def chat(
    db: AsyncSession,
    messages: list[dict],
    farmer_id: str | None = None,
    farmer_profile: dict | None = None,
    language: str = "en",
) -> dict:
    """RAG-powered multilingual chatbot."""
    last_user_message = next(
        (m["content"] for m in reversed(messages) if m["role"] == "user"), ""
    )

    # RAG: retrieve relevant knowledge for the last user message
    knowledge_docs = await semantic_search(db, last_user_message, top_k=4)
    knowledge_context = "\n\n".join(
        [f"[{d['title']}]: {d['content'][:400]}" for d in knowledge_docs]
    )

    # Build system context
    system_parts = [SYSTEM_CHAT]
    if knowledge_context:
        system_parts.append(f"\nRelevant Knowledge:\n{knowledge_context}")
    if farmer_profile:
        system_parts.append(
            f"\nFarmer Context: {farmer_profile.get('full_name')}, "
            f"Crop: {farmer_profile.get('primary_crop')}, "
            f"Soil: {farmer_profile.get('soil_type')}"
        )

    lang_map = {"kn": "Kannada", "hi": "Hindi", "ta": "Tamil", "te": "Telugu", "en": "English"}
    system_parts.append(f"\nRespond in {lang_map.get(language, 'English')}.")

    # Build LangChain messages
    lc_messages = [SystemMessage(content="\n".join(system_parts))]
    for msg in messages[-6:]:  # last 6 messages for context window
        if msg["role"] == "user":
            lc_messages.append(HumanMessage(content=msg["content"]))

    llm = get_llm()
    response = await llm.ainvoke(lc_messages)

    sources = [d["title"] for d in knowledge_docs if d.get("similarity", 0) > 0.7]

    return {
        "reply": response.content,
        "language": language,
        "sources": sources,
        "farmer_context_used": farmer_profile is not None,
    }


# ─── 5. Call Summarization (Telecalling) ─────────────

async def summarize_call(transcript: str, language: str = "en") -> dict:
    """Summarize a telecalling transcript and extract structured data."""
    prompt = f"""Analyze this call transcript and extract structured information.

Transcript:
{transcript}

Return JSON:
{{
  "summary": "2-3 sentence summary",
  "outcome": "interested|not_interested|callback|complaint|sale",
  "farmer_sentiment": "positive|neutral|negative",
  "key_points": ["point1", "point2"],
  "follow_up_action": "what needs to happen next",
  "products_discussed": ["product names mentioned"]
}}"""

    llm = get_llm()
    response = await llm.ainvoke([HumanMessage(content=prompt)])
    try:
        content = response.content
        start = content.find("{")
        end = content.rfind("}") + 1
        return json.loads(content[start:end])
    except (json.JSONDecodeError, ValueError):
        return {"summary": response.content, "outcome": "unknown"}


# ─── 6. Farmer Retention Risk Scoring ────────────────

async def score_retention(farmer_data: dict) -> dict:
    """Score farmer churn risk (0-100, higher = more at risk)."""
    prompt = f"""You are a farmer retention analyst. Score this farmer's churn risk.

Farmer Data:
- Last purchase: {farmer_data.get('last_purchase_days_ago', 'unknown')} days ago
- Total purchases: {farmer_data.get('total_purchases', 0)}
- Status: {farmer_data.get('status')}
- Interactions last 30 days: {farmer_data.get('recent_interactions', 0)}
- Soil sensor active: {farmer_data.get('has_active_sensor', False)}

Return JSON:
{{
  "risk_score": 0-100,
  "risk_level": "low|medium|high|critical",
  "top_factors": ["factor1", "factor2"],
  "recommended_action": "specific action to take"
}}"""

    llm = get_llm()
    response = await llm.ainvoke([HumanMessage(content=prompt)])
    try:
        content = response.content
        start = content.find("{")
        end = content.rfind("}") + 1
        return json.loads(content[start:end])
    except (json.JSONDecodeError, ValueError):
        return {"risk_score": 50, "risk_level": "medium", "top_factors": [], "recommended_action": "Follow up"}
