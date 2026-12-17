from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Integer, ForeignKey, Enum, DateTime, String
import datetime


from core.base_model import Base
from ..packages.models import Status, Package


class DHistroy(Base):
    __tablename__="delivery_history"
    
    id: Mapped[int]= mapped_column(
        Integer, primary_key=True, nullable=False
    )
    package: Mapped[Package]=mapped_column(
        ForeignKey("packages.id"), nullable=False
    )
    status: Mapped[Status]=mapped_column(
        Enum(Status), default=Status.CREATED
    )
    change_date: Mapped[datetime.datetime]=mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.datetime.now(datetime.timezone.utc)
    )
    comment: Mapped[str]=mapped_column(
        String(255), nullable=True
    )