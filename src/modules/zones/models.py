from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Integer, Float
from core.base_model import Base


class Zone(Base):
   __tablename__="zones" 

   id: Mapped[int]=mapped_column(
       Integer, nullable=False, primary_key=True
   )
   name: Mapped[str]=mapped_column(
       String(255), nullable=False
   )
   postal_code: Mapped[int]=mapped_column(
       Integer, nullable=False, unique=True
   )