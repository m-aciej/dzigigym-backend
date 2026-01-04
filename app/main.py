from fastapi import FastAPI, Request
from sentry_sdk.integrations.cloud_resource_context import context_getters

from strawberry.fastapi import GraphQLRouter
from app.graphql.schema import schema

from app.db.session import engine, SessionLocal
from app.db.base import Base

from app.models.osoby import Osoba
from app.models.loginy import Loginy
from app.models.klienci import Klienci
from app.models.pracownicy import Pracownik
from app.models.plany_karnetow import PlanKarnetu
from app.models.karnety import Karnet
from app.models.sale import Sale
from app.models.typy_zajec import TypyZajec
from app.models.grafiki import Grafiki
from app.models.rezerwacje import Rezerwacje
from app.models.historia_statusow_karnetow import HistoriaStatusowKarnetow
from app.models.tokeny_resetowania_hasla import TokenyResetowaniaHasla
from app.models.platnosci import Platnosci

from app.api.routes_osoby import router as osoby_router
app = FastAPI()
Base.metadata.create_all(bind=engine)

async def get_context(request: Request):
    db = SessionLocal()
    try:
        return {"request": request, "db": db}
    finally:
        db.close()

graph_app = GraphQLRouter(schema, context_getter=get_context)
app.include_router(osoby_router)
app.include_router(graph_app, prefix='/graphql')

@app.get("/")
def read_root():
    return {"message": "DzigiGym backend działa"}