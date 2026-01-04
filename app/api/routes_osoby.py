from datetime import datetime, timezone
from fastapi import APIRouter, Depends
from pydantic import BaseModel, EmailStr
from sqlalchemy.orm import Session

from app.dependencies import get_db
from app.models.osoby import Osoba

router = APIRouter(
    prefix="/osoby",
    tags=["osoby"],
)

class OsobaCreate(BaseModel):
    imie: str
    nazwisko: str
    email: str
    telefon: str | None = None

@router.post("/")
def create_osoba(data: OsobaCreate, db: Session = Depends(get_db)):
    db_osoba = Osoba(
        imie = data.imie,
        nazwisko = data.nazwisko,
        email = data.email,
        telefon = data.telefon,
        rola_systemowa="Klient",
        data_utworzenia = datetime.now(timezone.utc)
    )
    db.add(db_osoba)
    db.commit()
    db.refresh(db_osoba)
    return db_osoba

@router.get("/")
def list_osoby(db: Session = Depends(get_db)):
    osoby = db.query(Osoba).all()
    return osoby
