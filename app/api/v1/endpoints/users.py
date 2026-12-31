from http import HTTPStatus
from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_session
from app.repositories.user import (
    create_user,
    delete_user,
    get_user,
    list_users,
    update_user,
)
from app.schemas.schemas import UserRequest, UserResponse, UserUpdateRequest


router = APIRouter(
    prefix="/users",
    tags=["users"],
)


@router.get("/", response_model=list[UserResponse], status_code=HTTPStatus.OK)
def get_users(session: Session = Depends(get_session)):
    return list_users(session)


@router.get("/{user_id}", response_model=UserResponse, status_code=HTTPStatus.OK)
def get_user_by_id(user_id: UUID, session: Session = Depends(get_session)):
    return get_user(user_id, session)


@router.post("/", response_model=UserResponse, status_code=HTTPStatus.CREATED)
def post_user(new_user: UserRequest, session: Session = Depends(get_session)):
    return create_user(new_user, session)


@router.patch("/{user_id}", response_model=UserResponse, status_code=HTTPStatus.OK)
def patch_user(
    user_id: UUID,
    user_data: UserUpdateRequest,
    session: Session = Depends(get_session),
):
    return update_user(user_id, user_data, session)


@router.delete("/{user_id}", status_code=HTTPStatus.NO_CONTENT)
def remove_user(user_id: UUID, session: Session = Depends(get_session)):
    delete_user(user_id, session)
    return {
        "message": "Sucesso ao excluir",
        "user_id": user_id,
        "status": HTTPStatus.OK.value,
    }