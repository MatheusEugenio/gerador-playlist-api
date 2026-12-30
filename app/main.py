from fastapi import FastAPI

from app.api.v1.endpoints import users
from app.api.v1.endpoints import healths


app = FastAPI(
    title="Playlist Generator Api",
    description="Falou sobre músicas, api escutou, playlist surgiu",
    version="1.0",
)

app.include_router(healths.router)
app.include_router(users.router)