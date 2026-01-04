import strawberry
from datetime import datetime
from typing import List
from strawberry.types import Info

from app.graphql.types import Zajecia, Rezerwacje
from app.services.grafik_service import GrafikService
from app.services.rezerwacje_service import RezerwacjeService

@strawberry.type
class Query:
    @strawberry.field
    def ping(self) -> str:
        return 'pong'

    @strawberry.field
    def grafik(
            self,
            info: Info,
            data_od: datetime,
            data_do: datetime,
    ) -> List[Zajecia]:
        db = info.context["db"]
        wyniki = GrafikService.pobierz_grafik(db, data_od, data_do)

        return [
            Zajecia(
                id=g.id_grafiku,
                nazwa=t.nazwa,
                czas_rozpoczecia=g.data_rozpoczecia,
                czas_zakonczenia=g.data_zakonczenia,
                limit_miejsc=g.limit_miejsc,
                status=g.status,
            )
            for (g, t) in wyniki
        ]

@strawberry.type
class Mutation:
    @strawberry.mutation
    def rezerwuj_zajecia(self, info: Info, id_klienta: int, id_grafiku: int, zrodlo_rezerwacji: str = "web") -> Rezerwacje:
        db = info.context["db"]
        r = RezerwacjeService.rezerwuj_zajecia(db, id_klienta, id_grafiku, zrodlo_rezerwacji)
        return Rezerwacje(
            id = r.id_rezerwacji,
            id_klienta = r.id_klienta,
            id_grafiku = r.id_grafiku,
            status = r.status,
            zrodlo_rezerwacji = r.zrodlo_rezerwacji,
            data_rezerwacji = r.data_rezerwacji,
        )
schema = strawberry.Schema(query=Query, mutation=Mutation)


