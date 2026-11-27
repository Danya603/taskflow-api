
from sqlalchemy import select
from sqlalchemy.orm import Session


def create_item(db: Session, model, data: dict):
    item = model(**data)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def get_item(db: Session, model, item_id: int):
    return db.get(model, item_id)


def get_items(
    db: Session,
    model,
    skip: int = 0,
    limit: int = 100,
):
    statement = (
        select(model)
        .offset(skip)
        .limit(limit)
    )

    return list(db.scalars(statement).all())


def update_item(db: Session, item, data: dict):
    for key, value in data.items():
        setattr(item, key, value)

    db.commit()
    db.refresh(item)
    return item


def delete_item(db: Session, item):
    db.delete(item)
    db.commit()
