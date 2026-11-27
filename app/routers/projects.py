
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import crud
from app.database import get_db
from app.models import Project
from app.schemas import ProjectCreate, ProjectRead, ProjectUpdate


router = APIRouter(
    prefix="/v1/projects",
    tags=["Projects"],
)


@router.post("", response_model=ProjectRead, status_code=201)
def create_project(
    data: ProjectCreate,
    db: Session = Depends(get_db),
):
    return crud.create_item(db, Project, data.model_dump())


@router.get("", response_model=list[ProjectRead])
def get_projects(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
):
    return crud.get_items(db, Project, skip, limit)


@router.get("/{project_id}", response_model=ProjectRead)
def get_project(
    project_id: int,
    db: Session = Depends(get_db),
):
    project = crud.get_item(db, Project, project_id)

    if project is None:
        raise HTTPException(404, "Project not found")

    return project


@router.patch("/{project_id}", response_model=ProjectRead)
def update_project(
    project_id: int,
    data: ProjectUpdate,
    db: Session = Depends(get_db),
):
    project = crud.get_item(db, Project, project_id)

    if project is None:
        raise HTTPException(404, "Project not found")

    return crud.update_item(
        db,
        project,
        data.model_dump(exclude_unset=True),
    )


@router.delete("/{project_id}", status_code=204)
def delete_project(
    project_id: int,
    db: Session = Depends(get_db),
):
    project = crud.get_item(db, Project, project_id)

    if project is None:
        raise HTTPException(404, "Project not found")

    crud.delete_item(db, project)
