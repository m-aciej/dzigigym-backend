from sqlalchemy import Column, Integer, String, TIMESTAMP, ForeignKey
from sqlalchemy.orm import relationship

from app.db.base import Base
from app.models.osoby import Osoba

class Loginy(Base):
    __tablename__ = 'Loginy'

    id_osoby = Column(Integer, ForeignKey('Osoby.id_osoby'), primary_key=True)
    login_uzytkownika = Column(String(100), nullable=False, unique=True)
    haslo_hash = Column(String(255), nullable=False)
    ostatnie_logowanie = Column(TIMESTAMP, nullable=True)

    osoba = relationship(Osoba, backref="login")