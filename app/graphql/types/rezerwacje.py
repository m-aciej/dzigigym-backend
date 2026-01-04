import strawberry
from datetime import datetime

@strawberry.type
class Rezerwacje:
    id: int
    id_klienta: int
    id_grafiku: int
    status: str
    zrodlo_rezerwacji: str
    data_rezerwacji: datetime