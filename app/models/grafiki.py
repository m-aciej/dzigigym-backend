from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from app.db.base import Base

class Grafiki(Base):
    __tablename__ = 'Grafiki'

    id_grafiku = Column(Integer, primary_key=True, index=True)
    id_typu_zajec = Column(Integer, ForeignKey('Typy_zajec.id_typu_zajec'), nullable=False)
    id_sali = Column(Integer, ForeignKey('Sale.id_sali'), nullable=False)
    id_trenera = Column(Integer, ForeignKey('Pracownicy.id_osoby'), nullable=False)
    data_rozpoczecia = Column(DateTime, nullable=False)
    data_zakonczenia = Column(DateTime, nullable=False)
    limit_miejsc = Column(Integer, nullable=False)
    status = Column(String(20), nullable=False, default='planowane')
    rodzaj_sesji = Column(String(20), nullable=False)