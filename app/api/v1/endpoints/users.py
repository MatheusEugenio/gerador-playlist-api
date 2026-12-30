from http import HTTPStatus

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.schemas.schemas import UserRequest, UserResponse
from app.db.session import get_session
from app.repositories.user import create_user, list_users


router = APIRouter(
    prefix="/users",
    tags=["users"],
)

@router.get("", response_model= list[UserResponse], status_code=HTTPStatus.OK)
def get_users(session: Session= Depends(get_session)):
    return list_users(session)

@router.post("/", response_model= UserResponse, status_code=HTTPStatus.CREATED.value)
def post_user(new_user: UserRequest, session: Session= Depends(get_session)):
    return create_user(new_user, session)


