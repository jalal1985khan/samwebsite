"""Knowledge base entries — embedded and stored in pgvector for RAG."""
from sqlalchemy import String, Text
from sqlalchemy.orm import Mapped, mapped_column
from pgvector.sqlalchemy import Vector
from app.core.database import Base
from app.models.base import TimestampMixin, new_uuid


class KnowledgeBase(Base, TimestampMixin):
    __tablename__ = "knowledge_base"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=new_uuid)
    category: Mapped[str] = mapped_column(String, nullable=False, index=True)
    # category: crop_guide | soil_guide | pest_alert | product_usage | agronomy | faq
    title: Mapped[str] = mapped_column(String, nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    language: Mapped[str] = mapped_column(String, default="en")
    source: Mapped[str | None] = mapped_column(String)

    # pgvector — 768 dim from Gemini text-embedding-004
    embedding: Mapped[list[float] | None] = mapped_column(Vector(768))
