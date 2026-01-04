from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, TIMESTAMP, ForeignKey, DECIMAL
from app.db.base import Base

class Platnosci(Base):
    __tablename__ = "Platnosci"

    id_platnosci = Column(Integer, primary_key=True, index=True)
    id_klienta = Column(Integer, ForeignKey('Klienci.id_osoby'), nullable=False)
    id_karnetu = Column(Integer, ForeignKey('Karnety.id_karnetu'), nullable=False)
    kwota = Column(DECIMAL(10,2), nullable=False)
    data_utworzenia = Column(
        TIMESTAMP,
        nullable=False,
        default=lambda:datetime.now(timezone.utc).replace(tzinfo=None),
    )
    metoda_platnosci = Column(String(20), nullable=False)
    status = Column(String(20), nullable=False, default='potwierdzona')