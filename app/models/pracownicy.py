from sqlalchemy import Column, Integer, Date, String, ForeignKey
from sqlalchemy.orm import relationship

from app.db.base import Base
from app.models.osoby import Osoba

class Pracownik(Base):
    __tablename__ = 'Pracownicy'

    id_osoby = Column(Integer, ForeignKey("Osoby.id_osoby"), primary_key=True)
    stanowisko = Column(String(100), nullable=False)
    data_zatrudnienia = Column(Date, nullable=False)

    osoba = relationship(Osoba)