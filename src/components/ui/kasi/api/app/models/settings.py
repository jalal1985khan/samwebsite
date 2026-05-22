from sqlalchemy import String, Boolean
from sqlalchemy.orm import Mapped, mapped_column
from app.core.database import Base
from app.models.base import TimestampMixin, new_uuid


class SystemSetting(Base, TimestampMixin):
    """Master data: crops, soil types, farmer statuses, product units."""
    __tablename__ = "system_settings"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=new_uuid)
    org_id: Mapped[str] = mapped_column(String, nullable=False, index=True)
    category: Mapped[str] = mapped_column(String, nullable=False, index=True)
    # category values: primary_crop | soil_type | farmer_status | product_category | product_unit
    name: Mapped[str] = mapped_column(String, nullable=False)
    description: Mapped[str | None] = mapped_column(String)
    color: Mapped[str | None] = mapped_column(String)   # for farmer_status
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
