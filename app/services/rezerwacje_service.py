from datetime import datetime
from sqlalchemy.orm import Session

from app.models.rezerwacje import Rezerwacje
from app.models.grafiki import Grafiki

class RezerwacjeService:
    @staticmethod
    def rezerwuj_zajecia(db: Session, id_klienta: int, id_grafiku: int, zrodlo_rezerwacji: str = "web") -> Rezerwacje:
        grafik = db.query(Grafiki).filter(Grafiki.id_grafiku == id_grafiku).first()
        if not grafik:
            raise ValueError("Nie znaleziono zajęć o podanym id_grafiku")

        if grafik.data_zakonczenia <= datetime.now():
            raise ValueError("Nie mona zarezerwować zajęć, które juz się zakończyły")

        istniejaca_rezerwacja = (
            db.query(Rezerwacje)
            .filter(Rezerwacje.id_klienta == id_klienta)
            .filter(Rezerwacje.id_grafiku == id_grafiku)
            .filter(Rezerwacje.status == "aktywna")
            .first()
        )
        if istniejaca_rezerwacja:
            raise ValueError("Klient jest juz zapisany na te zajęcia")

        liczba_miejsc = (
            db.query(Rezerwacje)
            .filter(Rezerwacje.id_grafiku == id_grafiku)
            .filter(Rezerwacje.status == "aktywna")
            .count()
        )
        if liczba_miejsc >= grafik.limit_miejsc:
            raise ValueError("Brak wolnych miejsc na te zajęcia")

        rezerwacja_klienta = Rezerwacje(
            id_klienta = id_klienta,
            id_grafiku = id_grafiku,
            status = "aktywna",
            zrodlo_rezerwacji=zrodlo_rezerwacji,
        )
        db.add(rezerwacja_klienta)
        db.commit()
        db.refresh(rezerwacja_klienta)
        return rezerwacja_klienta

    @staticmethod
    def anuluj_rezerwacje(db: Session, id_rezerwacji: int) -> Rezerwacje:
        rezerawcje = db.query(Rezerwacje).filter(Rezerwacje.id_rezerwacji == id_rezerwacji).first()
        if not rezerawcje:
            raise ValueError("Nie znaleziono rezerwacji o podanym id_rezerwacji.")

        if rezerawcje.status == "anulowana":
            rezerawcje.status = "anulowana"
            db.commit()
            db.refresh(rezerawcje)

        return rezerawcje
