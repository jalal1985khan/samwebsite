from sqlalchemy import String, Float, ARRAY, Index
from sqlalchemy.orm import Mapped, mapped_column
from pgvector.sqlalchemy import Vector
from app.core.database import Base
from app.models.base import TimestampMixin, new_uuid


class Farmer(Base, TimestampMixin):
    __tablename__ = "farmers"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=new_uuid)
    org_id: Mapped[str] = mapped_column(String, nullable=False, index=True)
    
    # Basic info
    full_name: Mapped[str] = mapped_column(String, nullable=False)
    phone: Mapped[str] = mapped_column(String, nullable=False, index=True)
    village_id: Mapped[str] = mapped_column(String, nullable=False, index=True)
    
    # Location
    gps_lat: Mapped[float | None] = mapped_column(Float)
    gps_lng: Mapped[float | None] = mapped_column(Float)
    
    # Farm details
    total_land_acres: Mapped[float | None] = mapped_column(Float)
    primary_crop: Mapped[str | None] = mapped_column(String)
    secondary_crops: Mapped[list[str] | None] = mapped_column(ARRAY(String))
    soil_type: Mapped[str | None] = mapped_column(String)
    
    # Status
    status: Mapped[str] = mapped_column(String, default="lead", index=True)  # lead/prospect/customer/churned
    onboarded_by: Mapped[str | None] = mapped_column(String)
    
    # AI - pgvector embedding for RAG
    embedding: Mapped[list[float] | None] = mapped_column(Vector(768))  # Gemini text-embedding-004 = 768 dim

    __table_args__ = (
        Index("ix_farmers_org_status", "org_id", "status"),
        Index("ix_farmers_village", "village_id"),
        Index("ix_farmers_embedding", "embedding", postgresql_using="ivfflat"),  # pgvector index
    )
