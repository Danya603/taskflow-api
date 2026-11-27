
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import crud
from app.database import get_db
from app.models import Comment, Task, User
from app.schemas import CommentCreate, CommentRead, CommentUpdate


router = APIRouter(
    prefix="/v1/comments",
    tags=["Comments"],
)


@router.post("", response_model=CommentRead, status_code=201)
def create_comment(
    data: CommentCreate,
    db: Session = Depends(get_db),
):
    task = crud.get_item(db, Task, data.task_id)

    if task is None:
        raise HTTPException(404, "Task not found")

    author = crud.get_item(db, User, data.author_id)

    if author is None:
        raise HTTPException(404, "User not found")

    return crud.create_item(
        db,
        Comment,
        data.model_dump(),
    )


@router.get("", response_model=list[CommentRead])
def get_comments(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
):
    return crud.get_items(
        db,
        Comment,
        skip,
        limit,
    )


@router.get("/{comment_id}", response_model=CommentRead)
def get_comment(
    comment_id: int,
    db: Session = Depends(get_db),
):
    comment = crud.get_item(
        db,
        Comment,
        comment_id,
    )

    if comment is None:
        raise HTTPException(404, "Comment not found")

    return comment


@router.patch("/{comment_id}", response_model=CommentRead)
def update_comment(
    comment_id: int,
    data: CommentUpdate,
    db: Session = Depends(get_db),
):
    comment = crud.get_item(
        db,
        Comment,
        comment_id,
    )

    if comment is None:
        raise HTTPException(404, "Comment not found")

    return crud.update_item(
        db,
        comment,
        data.model_dump(exclude_unset=True),
    )


@router.delete("/{comment_id}", status_code=204)
def delete_comment(
    comment_id: int,
    db: Session = Depends(get_db),
):
    comment = crud.get_item(
        db,
        Comment,
        comment_id,
    )

    if comment is None:
        raise HTTPException(404, "Comment not found")

    crud.delete_item(db, comment)
