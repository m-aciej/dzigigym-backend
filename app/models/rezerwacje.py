from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, ForeignKey, UniqueConstraint
from strawberry.schema.types.base_scalars import DateTime

from app.db.base import Base

class Rezerwacje(Base):
    __tablename__ = "Rezerwacje"

    __table_args__ = (
        UniqueConstraint(
            "id_klienta",
            "id_grafiku",
            name = "uq_rezerwacje_klient_grafik"
        ),
    )

    id_rezerwacji = Column(Integer, primary_key=True, index=True)
    id_klienta = Column(Integer, ForeignKey('Klienci.id_osoby'), nullable=False)
    id_grafiku = Column(Integer, ForeignKey('Grafiki.id_grafiku'), nullable=False)
    status = Column(String(20), nullable=False, default='aktywna')
    zrodlo_rezerwacji = Column(String(20), nullable=False, default='web')
    data_rezerwacji = Column(DateTime, nullable=False, default=lambda: datetime.now(timezone.utc).replace(tzinfo=None))