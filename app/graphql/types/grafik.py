import strawberry
from datetime import datetime

@strawberry.type
class Zajecia:
    id: int
    nazwa: str
    czas_rozpoczecia: datetime
    czas_zakonczenia: datetime
    limit_miejsc: int
    status: str