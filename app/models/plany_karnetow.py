from sqlalchemy import Column, Integer, String, Text, Boolean, DECIMAL
from app.db.base import Base

class PlanKarnetu(Base):
    __tablename__ = "Plany_karnetow"

    id_planu = Column(Integer, primary_key = True, index=True)
    nazwa_planu = Column(String(50), nullable=False)
    opis = Column(Text, nullable=True)
    okres_dni = Column(Integer, nullable=False)
    cena = Column(DECIMAL(10, 2), nullable=False)
    aktywny = Column(Boolean, nullable=False, default=True)