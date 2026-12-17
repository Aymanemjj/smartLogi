from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Integer, Float, Enum, DateTime, ForeignKey
import enum
import datetime

from core.base_model import Base
from ..clients.models import Client
from ..recepients.models import Recepient
from ..zones.models import Zone
from ..couriers.models import Courier

class Status(enum.Enum):
    CREATED="created"
    COLLECTED="collected"
    INSTOCK="in_stock"
    ENTRANSIT="in_transit"
    DELIVERED="delivered"
    
class Priority(enum.Enum):
    BASE="base"
    NORMAL="normal"
    HOT="hot"

class Package(Base):
    __tablename__="packages"
    
    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, nullable=False
    )
    follow_number: Mapped[int] = mapped_column(
        Integer, nullable=False, unique=True
    )
    description: Mapped[str] = mapped_column(
        String(255), nullable=True
    )
    weight: Mapped[float] = mapped_column(
        Float, nullable=True
    )
    status: Mapped[Status] = mapped_column(
        Enum(Status), nullable=False, default=Status.CREATED
    )
    priority: Mapped[Priority] = mapped_column(
        Enum(Priority), nullable=False, default=Priority.NORMAL
    )
    destination_city: Mapped[str]= mapped_column(
        String(100), nullable=False
    )
    creation_date: Mapped[datetime.datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, 
        default=lambda: datetime.datetime.now(datetime.timezone.utc)
    )
    path_road_proof: Mapped[str] = mapped_column(
        String(100), nullable=True
    )
    client : Mapped[Client] = mapped_column(
        ForeignKey("clinets.id"), nullable=False
    )
    recepient: Mapped[Recepient] = mapped_column(
        ForeignKey("recepients.id"), nullable=False
    )
    zone : Mapped[Zone] = mapped_column(
        ForeignKey("zones.id"), nullable=False
    )
    courier : Mapped[Courier] = mapped_column(
        ForeignKey("couriers.id"), nullable=False
    )