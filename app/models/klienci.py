from sqlalchemy import Column, Integer, Date, String, ForeignKey
from sqlalchemy.orm import relationship

from app.db.base import Base
from app.models.osoby import Osoba


class Klienci(Base):
    __tablename__ = "Klienci"

    id_osoby = Column(Integer, ForeignKey("Osoby.id_osoby"), primary_key=True)
    data_rejestracji = Column(Date, nullable=False)
    id_trener_opiekuna = Column(Integer, nullable=True)
    status_czlonkostwa = Column(String(30), nullable=False)

    osoba = relationship(Osoba)