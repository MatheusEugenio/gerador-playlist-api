from http import HTTPStatus
from sqlalchemy import text

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.db.session import get_session

router = APIRouter(prefix="/healths", tags=["health"])

@router.get("/")
def health_check(session: Session = Depends(get_session)):

    try:
        session.execute(text("SELECT 1"))
        print("Iniciando aplicação...")

        return {
            'status': HTTPStatus.OK.name,
            'status_code': HTTPStatus.OK.value,
        }

    except SQLAlchemyError:
        raise HTTPException(
            status_code=503,
            detail="Serviço temporariamente indisponivel"
        )
