from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Integer, Float
from core.base_model import Base


class Client(Base):
    __tablename__="clients"
    
    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, nullable=False
    )
    firstname: Mapped[str] = mapped_column(
        String(100), nullable=False
    )
    lastname: Mapped[str] = mapped_column(
        String(100), nullable=False
    )
    email: Mapped[str] = mapped_column(
        String(255), nullable=True, unique=True
    )
    phone_number: Mapped[str] = mapped_column(
        String(10), nullable=False
    )
    address: Mapped[str] = mapped_column(
        String(255), nullable=False
    )