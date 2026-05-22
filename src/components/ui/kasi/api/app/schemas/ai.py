from pydantic import BaseModel


class ChatMessage(BaseModel):
    role: str  # user | assistant
    content: str


class ChatRequest(BaseModel):
    farmer_id: str | None = None
    messages: list[ChatMessage]
    language: str = "en"  # en | kn | hi | ta | te


class ChatResponse(BaseModel):
    reply: str
    language: str
    sources: list[str] = []
    farmer_context_used: bool = False


class RecommendationRequest(BaseModel):
    farmer_id: str
    sensor_reading: dict | None = None  # latest sensor data if available


class RecommendationResponse(BaseModel):
    farmer_id: str
    recommendations: list[dict]
    soil_health_score: float | None = None
    language: str = "en"


class EmbedRequest(BaseModel):
    text: str
    category: str = "general"
