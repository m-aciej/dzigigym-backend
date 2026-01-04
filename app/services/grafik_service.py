from datetime import datetime
from sqlalchemy.orm import Session

from app.models.grafiki import Grafiki
from app.models.typy_zajec import TypyZajec

class GrafikService:
    @staticmethod
    def pobierz_grafik(db: Session, data_od: datetime, data_do: datetime):
        return (
            db.query(Grafiki, TypyZajec)
            .join(TypyZajec, Grafiki.id_typu_zajec == TypyZajec.id_typu_zajec)
            .filter(Grafiki.data_rozpoczecia >= data_od)
            .filter(Grafiki.data_rozpoczecia < data_do)
            .filter(TypyZajec.aktywne == True)
            .order_by(Grafiki.data_rozpoczecia.asc())
            .all()
        )