from sqlalchemy import Column, Integer, String, Text, Boolean, false
from app.db.base import Base

class TypyZajec(Base):
    __tablename__ = "Typy_zajec"

    id_typu_zajec = Column(Integer, primary_key=True, index=True)
    nazwa = Column(String(50), nullable=False)
    opis = Column(Text, nullable=True)
    poziom_trudnosci = Column(String(20), nullable=True)
    czas_trwania_min = Column(Integer, nullable=False)
    aktywne = Column(Boolean, nullable=False, default=True)