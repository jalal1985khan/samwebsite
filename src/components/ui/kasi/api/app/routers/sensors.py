"""Sensor router — device management (Postgres) + readings (MongoDB)."""
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.core.database import get_db
from app.core.auth import get_current_user, CurrentUser
from app.core.mongo import sensor_readings_col
from app.models.sensor import Sensor

router = APIRouter(prefix="/api/v1/sensors", tags=["sensors"])


@router.get("")
async def list_sensors(
    farmer_id: str | None = None,
    status: str | None = None,
    current_user: CurrentUser = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    query = select(Sensor).where(Sensor.org_id == current_user.org_id)
    if farmer_id:
        query = query.where(Sensor.farmer_id == farmer_id)
    if status:
        query = query.where(Sensor.status == status)

    result = await db.execute(query)
    sensors = result.scalars().all()
    return {"data": [
        {
            "id": s.id, "sensor_code": s.sensor_code, "farmer_id": s.farmer_id,
            "field_id": s.field_id, "field_name": s.field_name,
            "sensor_type": s.sensor_type, "status": s.status,
            "battery_level": s.battery_level, "signal_strength": s.signal_strength,
            "gps_lat": s.gps_lat, "gps_lng": s.gps_lng,
        }
        for s in sensors
    ]}


@router.post("", status_code=201)
async def create_sensor(
    body: dict,
    current_user: CurrentUser = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    sensor = Sensor(org_id=current_user.org_id, **body)
    db.add(sensor)
    await db.commit()
    await db.refresh(sensor)
    return {"data": {"id": sensor.id, "sensor_code": sensor.sensor_code}}


@router.get("/{sensor_id}/readings")
async def get_sensor_readings(
    sensor_id: str,
    limit: int = Query(50, ge=1, le=500),
    current_user: CurrentUser = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Get historical readings from MongoDB."""
    result = await db.execute(
        select(Sensor).where(Sensor.id == sensor_id, Sensor.org_id == current_user.org_id)
    )
    sensor = result.scalar_one_or_none()
    if not sensor:
        raise HTTPException(status_code=404, detail={"code": "SENSOR_NOT_FOUND", "message": "Sensor not found"})

    cursor = sensor_readings_col().find(
        {"sensor_id": sensor_id},
        sort=[("timestamp", -1)],
        limit=limit,
    )
    readings = []
    async for doc in cursor:
        doc.pop("_id", None)
        readings.append(doc)

    return {"data": readings}


@router.post("/{sensor_id}/readings", status_code=201)
async def ingest_reading(
    sensor_id: str,
    body: dict,
    current_user: CurrentUser = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Ingest a new sensor reading into MongoDB and update device status in Postgres."""
    result = await db.execute(
        select(Sensor).where(Sensor.id == sensor_id, Sensor.org_id == current_user.org_id)
    )
    sensor = result.scalar_one_or_none()
    if not sensor:
        raise HTTPException(status_code=404, detail={"code": "SENSOR_NOT_FOUND", "message": "Sensor not found"})

    # Store reading in MongoDB
    reading = {
        "sensor_id": sensor_id,
        "farmer_id": sensor.farmer_id,
        "field_id": sensor.field_id,
        "timestamp": datetime.utcnow(),
        **body,
    }
    await sensor_readings_col().insert_one(reading)

    # Update device status in Postgres
    sensor.status = "online"
    sensor.battery_level = body.get("battery_level", sensor.battery_level)
    sensor.signal_strength = body.get("signal_strength", sensor.signal_strength)
    await db.commit()

    return {"data": {"message": "Reading ingested"}}
