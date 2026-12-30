from http import HTTPStatus
from uuid import UUID

from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.orm import Session

from app.models.models import OAuthAccount, PlaylistRequest, User
from app.schemas.schemas import UserRequest, UserUpdateRequest


def get_user(user_id: UUID, session: Session) -> User:
    user = session.scalar(select(User).where(User.id == user_id))

    if user is None:
        raise HTTPException(
            status_code=HTTPStatus.NOT_FOUND.value,
            detail="Usuário não encontrado",
        )

    return user


def create_user(new_user: UserRequest, session: Session) -> User:
    name = new_user.name.strip()
    email = new_user.email.strip()

    if not name or not email or name == "string" or email == "string":
        raise HTTPException(
            status_code=HTTPStatus.BAD_REQUEST.value,
            detail="Nome ou email inválido",
        )

    email_exists = session.scalar(
        select(User.id).where(User.email == email)
    )

    if email_exists:
        raise HTTPException(
            status_code=HTTPStatus.CONFLICT.value,
            detail="Email já cadastrado",
        )

    user = User(name=name, email=email)

    try:
        session.add(user)
        session.commit()
        session.refresh(user)
    except IntegrityError as exc:
        session.rollback()
        raise HTTPException(
            status_code=HTTPStatus.CONFLICT.value,
            detail="Email já cadastrado",
        ) from exc
    except SQLAlchemyError as exc:
        session.rollback()
        raise HTTPException(
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR.value,
            detail="Erro ao gravar o usuário no banco",
        ) from exc

    return user


def list_users(session: Session) -> list[User]:
    return session.scalars(select(User)).all()


def update_user(
    user_id: UUID,
    user_data: UserUpdateRequest,
    session: Session,
) -> User:
    user = get_user(user_id, session)
    update_data = user_data.model_dump(exclude_unset=True)

    if not update_data:
        raise HTTPException(
            status_code=HTTPStatus.BAD_REQUEST.value,
            detail="Informe ao menos um campo para atualização",
        )

    for field, value in update_data.items():
        if value is None:
            raise HTTPException(
                status_code=HTTPStatus.BAD_REQUEST.value,
                detail=f"O campo {field} não pode ser nulo",
            )

        value = value.strip()
        if not value or value == "string":
            raise HTTPException(
                status_code=HTTPStatus.BAD_REQUEST.value,
                detail=f"Valor inválido para o campo {field}",
            )
        update_data[field] = value

    if "email" in update_data:
        email_exists = session.scalar(
            select(User.id).where(
                User.email == update_data["email"],
                User.id != user_id,
            )
        )
        if email_exists:
            raise HTTPException(
                status_code=HTTPStatus.CONFLICT.value,
                detail="Email já cadastrado",
            )

    for field, value in update_data.items():
        setattr(user, field, value)

    try:
        session.commit()
        session.refresh(user)
    except IntegrityError as exc:
        session.rollback()
        raise HTTPException(
            status_code=HTTPStatus.CONFLICT.value,
            detail="Email já cadastrado",
        ) from exc
    except SQLAlchemyError as exc:
        session.rollback()
        raise HTTPException(
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR.value,
            detail="Erro ao atualizar o usuário",
        ) from exc

    return user


def delete_user(user_id: UUID, session: Session) -> None:
    user = get_user(user_id, session)

    has_oauth_account = session.scalar(
        select(OAuthAccount.id)
        .where(OAuthAccount.user_id == user_id)
        .limit(1)
    )
    has_playlist_request = session.scalar(
        select(PlaylistRequest.id)
        .where(PlaylistRequest.user_id == user_id)
        .limit(1)
    )

    if has_oauth_account or has_playlist_request:
        raise HTTPException(
            status_code=HTTPStatus.CONFLICT.value,
            detail=(
                "Não é possível excluir o usuário: existem contas OAuth "
                "ou solicitações de playlist vinculadas"
            ),
        )

    try:
        session.delete(user)
        session.commit()
    except IntegrityError as exc:
        session.rollback()
        raise HTTPException(
            status_code=HTTPStatus.CONFLICT.value,
            detail="Não é possível excluir o usuário porque existem registros vinculados",
        ) from exc
    except SQLAlchemyError as exc:
        session.rollback()
        raise HTTPException(
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR.value,
            detail="Erro ao excluir o usuário",
        ) from exc
