from http import HTTPStatus

from fastapi import HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.models.models import User
from app.schemas.schemas import UserRequest

def create_user(new_user: UserRequest, session: Session):

    if not new_user:
        raise HTTPException(
            detail="Objeto vazio",
            status_code=HTTPStatus.BAD_REQUEST.value,
        )

    name = new_user.name.strip()
    email = new_user.email.strip()

    if not name or not email:
        raise HTTPException(
            detail="Nome ou email vazio",
            status_code=HTTPStatus.BAD_REQUEST.value,
        )

    if name == "string" or email == "string":
        raise HTTPException(
            detail="Nome ou email inválido",
            status_code=HTTPStatus.BAD_REQUEST.value,
        )

    email_encontrado = session.scalars(
        select(User.email).where(User.email == email)
    ).first()

    if email_encontrado:
        raise HTTPException(
            detail="Email ja existe",
            status_code=HTTPStatus.CONFLICT.value,
        )

    user = User(
        name=name,
        email=email,
    )

    try:
        session.add(user)
        session.commit()
    except Exception:
        session.rollback()
        raise HTTPException(
            detail="Erro ao gravar o usuario no banco",
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR.value,
        )
    finally:
        session.refresh(user)

    return user

def list_users(session: Session):
    return session.scalars(
        select(User)
    ).all()