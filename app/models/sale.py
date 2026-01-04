from sqlalchemy import Column, Integer, String, Boolean
from app.db.base import Base

class Sale(Base):
    __tablename__ = "Sale"

    id_sali = Column(Integer, primary_key=True, index=True)
    nazwa_sali = Column(String(50), nullable=False)
    pojemnosc = Column(Integer, nullable=False)
    aktywna = Column(Boolean, nullable=False, default=True)