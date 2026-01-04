from sqlalchemy import Column, Integer, String, Date, Boolean, TIMESTAMP
from app.db.base import Base

class Osoba(Base):
    __tablename__ = 'Osoby'

    id_osoby = Column(Integer, primary_key=True, index=True)
    imie = Column(String(50), nullable=False)
    nazwisko = Column(String(50), nullable=False)
    data_urodzenia = Column(Date, nullable=True)
    email = Column(String(100), nullable=False, unique=True, index=True)
    telefon = Column(String(20), nullable=True)
    rola_systemowa = Column(String(20), nullable=False)
    data_utworzenia = Column(TIMESTAMP, nullable=False)