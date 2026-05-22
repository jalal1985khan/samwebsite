from sqlalchemy import String, Boolean
from sqlalchemy.orm import Mapped, mapped_column
from app.core.database import Base
from app.models.base import TimestampMixin, new_uuid


class User(Base, TimestampMixin):
    __tablename__ = "users"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=new_uuid)
    org_id: Mapped[str] = mapped_column(String, nullable=False, index=True)
    supabase_uid: Mapped[str] = mapped_column(String, unique=True, nullable=False)

    full_name: Mapped[str] = mapped_column(String, nullable=False)
    email: Mapped[str] = mapped_column(String, unique=True, nullable=False)
    phone: Mapped[str | None] = mapped_column(String)
    role: Mapped[str] = mapped_column(String, nullable=False)
    status: Mapped[str] = mapped_column(String, default="active")  # active/inactive/suspended

    # Geographic scope (only one is set based on role)
    state_id: Mapped[str | None] = mapped_column(String)
    district_id: Mapped[str | None] = mapped_column(String)
    taluk_id: Mapped[str | None] = mapped_column(String)
    panchayat_id: Mapped[str | None] = mapped_column(String)
    village_id: Mapped[str | None] = mapped_column(String)

    language_preference: Mapped[str] = mapped_column(String, default="en")
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
