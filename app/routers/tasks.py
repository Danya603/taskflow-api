
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app import crud
from app.database import get_db
from app.models import Task
from app.schemas import TaskCreate, TaskRead, TaskUpdate


router = APIRouter(
    prefix="/v1/tasks",
    tags=["Tasks"],
)


@router.post("", response_model=TaskRead, status_code=201)
def create_task(
    data: TaskCreate,
    db: Session = Depends(get_db),
):
    return crud.create_item(db, Task, data.model_dump())



@router.get("", response_model=list[TaskRead])
def get_tasks(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    status: str | None = None,
    priority: str | None = None,
    project_id: int | None = None,
    assignee_id: int | None = None,
    label_id: int | None = None,
    sort_by: str = "created_at",
    sort_order: str = "desc",
    db: Session = Depends(get_db),
):
    query = db.query(Task)

    if status is not None:
        query = query.filter(Task.status == status)

    if priority is not None:
        query = query.filter(Task.priority == priority)

    if project_id is not None:
        query = query.filter(Task.project_id == project_id)

    if assignee_id is not None:
        query = query.filter(Task.assignee_id == assignee_id)

    if label_id is not None:
        query = query.filter(Task.label_id == label_id)

    sort_columns = {
        "created_at": Task.created_at,
        "priority": Task.priority,
        "status": Task.status,
        "title": Task.title,
    }

    if sort_by not in sort_columns:
        raise HTTPException(
            status_code=422,
            detail="Invalid sort_by value",
        )

    if sort_order not in ("asc", "desc"):
        raise HTTPException(
            status_code=422,
            detail="Invalid sort_order value",
        )

    column = sort_columns[sort_by]

    if sort_order == "asc":
        query = query.order_by(column.asc())
    else:
        query = query.order_by(column.desc())

    return query.offset(skip).limit(limit).all()


@router.get("/{task_id}", response_model=TaskRead)
def get_task(
    task_id: int,
    db: Session = Depends(get_db),
):
    task = crud.get_item(db, Task, task_id)

    if task is None:
        raise HTTPException(404, "Task not found")

    return task


@router.patch("/{task_id}", response_model=TaskRead)
def update_task(
    task_id: int,
    data: TaskUpdate,
    db: Session = Depends(get_db),
):
    task = crud.get_item(db, Task, task_id)

    if task is None:
        raise HTTPException(404, "Task not found")

    return crud.update_item(
        db,
        task,
        data.model_dump(exclude_unset=True),
    )


@router.delete("/{task_id}", status_code=204)
def delete_task(
    task_id: int,
    db: Session = Depends(get_db),
):
    task = crud.get_item(db, Task, task_id)

    if task is None:
        raise HTTPException(404, "Task not found")

    crud.delete_item(db, task)
