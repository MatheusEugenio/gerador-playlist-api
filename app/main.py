from fastapi import FastAPI

from app.api.v1.endpoints import health
from app.db.session import create_tables

app = FastAPI(
    title="Playlist Generator Api",
    description="Falou sobre músicas, api escutou, playlist surgiu",
    version="1.0",
)

app.include_router(health.router)

create_tables()