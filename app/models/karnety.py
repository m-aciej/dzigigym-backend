from datetime import datetime, timezone
from sqlalchemy import Column, Integer, Date, Boolean, String, TIMESTAMP, ForeignKey
from sqlalchemy.orm import relationship

from app.db.base import Base
from app.models.klienci import Klienci
from app.models.plany_karnetow import PlanKarnetu

class Karnet(Base):
    __tablename__ = 'Karnety'

    id_karnetu = Column(Integer, primary_key=True, index=True)
    id_klienta = Column(Integer, ForeignKey("Klienci.id_osoby"), nullable=False)
    id_planu = Column(Integer, ForeignKey("Plany_karnetow.id_planu"), nullable=False)
    data_rozpoczecia = Column(Date, nullable=False)
    data_zakonczenia = Column(Date, nullable=False)
    auto_odnowienia = Column(Boolean, nullable=False, default=False)
    status = Column(String(20), nullable=False, default="Aktywne")
    utworzono = Column(TIMESTAMP, nullable=False, default=lambda: datetime.now(timezone.utc).replace(tzinfo=None))

    klient = relationship(Klienci, backref="karnety")
    plan = relationship(PlanKarnetu, backref="karnety")