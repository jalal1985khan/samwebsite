"""MongoDB Atlas async connection via Motor."""
from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase
from app.core.config import get_settings

settings = get_settings()

_client: AsyncIOMotorClient | None = None


def get_mongo_client() -> AsyncIOMotorClient:
    global _client
    if _client is None:
        _client = AsyncIOMotorClient(settings.MONGODB_URL)
    return _client


def get_mongo_db() -> AsyncIOMotorDatabase:
    return get_mongo_client()[settings.MONGODB_DB_NAME]


# Collection accessors — one per domain
def interactions_col():
    return get_mongo_db()["farmer_interactions"]

def sensor_readings_col():
    return get_mongo_db()["sensor_readings"]

def ai_logs_col():
    return get_mongo_db()["ai_logs"]

def voice_notes_col():
    return get_mongo_db()["voice_notes"]

def photos_col():
    return get_mongo_db()["photos"]


async def close_mongo() -> None:
    global _client
    if _client:
        _client.close()
        _client = None
