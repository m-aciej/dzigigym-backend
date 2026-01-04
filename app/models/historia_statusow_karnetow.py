from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, TIMESTAMP, ForeignKey
from app.db.base import Base

class HistoriaStatusowKarnetow(Base):
    __tablename__ = 'Historia_statusow_karnetow'

    id_historii = Column(Integer, primary_key=True, index=True)
    id_karnetu = Column(Integer, ForeignKey('Karnety.id_karnetu'), nullable=False)
    stary_status = Column(String(20), nullable=False)
    nowy_status = Column(String(20), nullable=False)
    data_zmiany = Column(TIMESTAMP, nullable=False, default= lambda:datetime.now(timezone.utc).replace(tzinfo=None))
    zrodlo_zmiany = Column(String(30), nullable=False)