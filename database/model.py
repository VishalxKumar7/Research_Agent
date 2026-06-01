from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import JSON
from sqlalchemy.orm import DeclarativeBase
import sqlalchemy.dialects.postgresql as pg
from datetime import datetime
import uuid

class Base(DeclarativeBase):
    pass

class ResearchReport(Base):
    __tablename__ = "research_reports"

    id: Mapped[uuid.UUID] = mapped_column(
        pg.UUID(as_uuid=True),
        nullable=False,
        primary_key=True,
        default=uuid.uuid4
    )
    session_id: Mapped[str] = mapped_column(nullable=False, index=True)
    topic: Mapped[str] = mapped_column(nullable=False)
    key_points: Mapped[list] = mapped_column(JSON, nullable=False)
    sources: Mapped[list] = mapped_column(JSON, nullable=False)
    final_report: Mapped[str] = mapped_column(nullable=False)
    created_at: Mapped[datetime] = mapped_column(pg.TIMESTAMP, default=datetime.now)
