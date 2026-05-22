"""Stats/KPI router — Redis-cached dashboard metrics."""
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from app.core.database import get_db
from app.core.auth import get_current_user, CurrentUser
from app.core.redis import cache_get, cache_set, CACHE_TTL
from app.models.farmer import Farmer
from app.models.sensor import Sensor

router = APIRouter(prefix="/api/v1/stats", tags=["stats"])


@router.get("/dashboard")
async def get_dashboard_stats(
    current_user: CurrentUser = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Main dashboard KPIs — cached for 5 minutes."""
    cache_key = f"stats:dashboard:{current_user.org_id}"
    cached = await cache_get(cache_key)
    if cached:
        return {"data": cached, "cached": True}

    # Farmer counts by status
    farmer_counts = await db.execute(
        select(Farmer.status, func.count(Farmer.id))
        .where(Farmer.org_id == current_user.org_id)
        .group_by(Farmer.status)
    )
    status_map = dict(farmer_counts.fetchall())

    total_farmers = sum(status_map.values())
    customers = status_map.get("customer", 0)
    leads = status_map.get("lead", 0)
    prospects = status_map.get("prospect", 0)
    churned = status_map.get("churned", 0)

    # Sensor counts
    sensor_counts = await db.execute(
        select(Sensor.status, func.count(Sensor.id))
        .where(Sensor.org_id == current_user.org_id)
        .group_by(Sensor.status)
    )
    sensor_map = dict(sensor_counts.fetchall())
    total_sensors = sum(sensor_map.values())
    online_sensors = sensor_map.get("online", 0)

    stats = {
        "farmers": {
            "total": total_farmers,
            "customers": customers,
            "leads": leads,
            "prospects": prospects,
            "churned": churned,
            "conversion_rate": round((customers / total_farmers * 100), 1) if total_farmers else 0,
        },
        "sensors": {
            "total": total_sensors,
            "online": online_sensors,
            "offline": total_sensors - online_sensors,
            "uptime_pct": round((online_sensors / total_sensors * 100), 1) if total_sensors else 0,
        },
    }

    await cache_set(cache_key, stats, CACHE_TTL["dashboard_stats"])
    return {"data": stats, "cached": False}
