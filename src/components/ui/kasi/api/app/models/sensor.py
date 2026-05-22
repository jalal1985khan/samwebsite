from sqlalchemy import String, Float, Boolean
from sqlalchemy.orm import Mapped, mapped_column
from app.core.database import Base
from app.models.base import TimestampMixin, new_uuid


class Sensor(Base, TimestampMixin):
    __tablename__ = "sensors"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=new_uuid)
    org_id: Mapped[str] = mapped_column(String, nullable=False, index=True)
    sensor_code: Mapped[str] = mapped_column(String, unique=True, nullable=False)
    farmer_id: Mapped[str] = mapped_column(String, nullable=False, index=True)
    field_id: Mapped[str | None] = mapped_column(String, index=True)
    field_name: Mapped[str | None] = mapped_column(String)

    sensor_type: Mapped[str] = mapped_column(String, default="RS485-7in1")
    installation_depth_cm: Mapped[int | None] = mapped_column()
    gps_lat: Mapped[float | None] = mapped_column(Float)
    gps_lng: Mapped[float | None] = mapped_column(Float)

    status: Mapped[str] = mapped_column(String, default="online")  # online/offline
    battery_level: Mapped[int | None] = mapped_column()
    signal_strength: Mapped[int | None] = mapped_column()
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
