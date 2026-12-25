from http import HTTPStatus

from fastapi import FastAPI


app = FastAPI(
    title="Playlist Generator Api",
    description="Falou sobre músicas, api escutou, playlist surgiu",
    version="1.0",
)

@app.get("/health")
def health():
    print("Aplicação iniciada com sucesso!")
    return {"status": HTTPStatus.OK.value}