
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app import crud
from app.database import get_db
from app.models import User
from app.schemas import UserCreate, UserRead, UserUpdate


router = APIRouter(
    prefix="/v1/users",
    tags=["Users"],
)


@router.post(
    "",
    response_model=UserRead,
    status_code=status.HTTP_201_CREATED,
)
def create_user(
    data: UserCreate,
    db: Session = Depends(get_db),
):
    existing_user = db.scalar(
        select(User).where(User.email == data.email)
    )

    if existing_user:
        raise HTTPException(
            status_code=409,
            detail="User with this email already exists",
        )

    try:
        return crud.create_item(db, User, data.model_dump())
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="User with this email already exists",
        )


@router.get("", response_model=list[UserRead])
def get_users(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
):
    return crud.get_items(db, User, skip, limit)


@router.get("/{user_id}", response_model=UserRead)
def get_user(
    user_id: int,
    db: Session = Depends(get_db),
):
    user = crud.get_item(db, User, user_id)

    if user is None:
        raise HTTPException(404, "User not found")

    return user


@router.patch("/{user_id}", response_model=UserRead)
def update_user(
    user_id: int,
    data: UserUpdate,
    db: Session = Depends(get_db),
):
    user = crud.get_item(db, User, user_id)

    if user is None:
        raise HTTPException(404, "User not found")

    update_data = data.model_dump(exclude_unset=True)

    if "email" in update_data:
        existing_user = db.scalar(
            select(User).where(
                User.email == update_data["email"],
                User.id != user_id,
            )
        )

        if existing_user:
            raise HTTPException(
                409,
                "User with this email already exists",
            )

    try:
        return crud.update_item(db, user, update_data)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            409,
            "User with this email already exists",
        )


@router.delete(
    "/{user_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_user(
    user_id: int,
    db: Session = Depends(get_db),
):
    user = crud.get_item(db, User, user_id)

    if user is None:
        raise HTTPException(404, "User not found")

    crud.delete_item(db, user)
