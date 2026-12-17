from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Integer, Float, ForeignKey
from core.base_model import Base
from ..zones.models import Zone


class Courier(Base):
    __tablename__="couriers"
    
    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, nullable=False
    )
    firstname: Mapped[str] = mapped_column(
        String(100), nullable=False
    )
    lastname: Mapped[str] = mapped_column(
        String(100), nullable=False
    )
    phone_number: Mapped[str] = mapped_column(
        String(10), nullable=False
    )
    vehicle: Mapped[str] = mapped_column(
        String(100), nullable=False
    )
    zone: Mapped[Zone] = mapped_column(ForeignKey("zones.id"))