
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import crud
from app.database import get_db
from app.models import Label
from app.schemas import LabelCreate, LabelRead, LabelUpdate


router = APIRouter(
    prefix="/v1/labels",
    tags=["Labels"],
)


@router.post("", response_model=LabelRead, status_code=201)
def create_label(
    data: LabelCreate,
    db: Session = Depends(get_db),
):
    return crud.create_item(
        db,
        Label,
        data.model_dump(),
    )


@router.get("", response_model=list[LabelRead])
def get_labels(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
):
    return crud.get_items(db, Label, skip, limit)


@router.get("/{label_id}", response_model=LabelRead)
def get_label(
    label_id: int,
    db: Session = Depends(get_db),
):
    label = crud.get_item(db, Label, label_id)

    if label is None:
        raise HTTPException(404, "Label not found")

    return label


@router.patch("/{label_id}", response_model=LabelRead)
def update_label(
    label_id: int,
    data: LabelUpdate,
    db: Session = Depends(get_db),
):
    label = crud.get_item(db, Label, label_id)

    if label is None:
        raise HTTPException(404, "Label not found")

    return crud.update_item(
        db,
        label,
        data.model_dump(exclude_unset=True),
    )


@router.delete("/{label_id}", status_code=204)
def delete_label(
    label_id: int,
    db: Session = Depends(get_db),
):
    label = crud.get_item(db, Label, label_id)

    if label is None:
        raise HTTPException(404, "Label not found")

    crud.delete_item(db, label)
