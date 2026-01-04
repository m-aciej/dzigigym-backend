from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, TIMESTAMP, Boolean, ForeignKey
from app.db.base import Base

class TokenyResetowaniaHasla(Base):
    __tablename__ = 'Tokeny_resetowania_hasla'

    id_tokenu = Column(Integer, primary_key=True, index=True)
    id_osoby = Column(Integer, ForeignKey('Osoby.id_osoby'), nullable=False)
    token = Column(String(255), nullable=False, unique=True)
    data_utwordzenia = Column(
        TIMESTAMP,
        nullable=False,
        default=lambda:datetime.now(timezone.utc).replace(tzinfo=None),
    )
    expires_at = Column(TIMESTAMP, nullable=False)
    used = Column(Boolean, nullable=False, default=False)