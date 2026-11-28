from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


# Общие настройки схем
class BaseSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)


# --------------------
# USERS
# --------------------


class UserCreate(BaseSchema):
    email: str = Field(
        min_length=5,
        max_length=255,
        pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$",
    )
    display_name: str = Field(min_length=1, max_length=255)
    role: Literal["operator", "admin"] = "operator"


class UserUpdate(BaseSchema):
    email: str | None = Field(
        default=None,
        min_length=5,
        max_length=255,
        pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$",
    )
    display_name: str | None = Field(
        default=None,
        min_length=1,
        max_length=255,
    )
    role: Literal["operator", "admin"] | None = None


class UserRead(BaseSchema):
    id: int
    email: str
    display_name: str
    role: str
    created_at: datetime


# --------------------
# PROJECTS
# --------------------


class ProjectCreate(BaseSchema):
    name: str = Field(min_length=1, max_length=200)
    description: str = ""


class ProjectUpdate(BaseSchema):
    name: str | None = Field(
        default=None,
        min_length=1,
        max_length=200,
    )
    description: str | None = None


class ProjectRead(BaseSchema):
    id: int
    name: str
    description: str
    created_at: datetime


# --------------------
# LABELS
# --------------------


class LabelCreate(BaseSchema):
    name: str = Field(min_length=1, max_length=64)
    color: str = Field(
        default="#6b7280",
        pattern=r"^#[0-9A-Fa-f]{6}$",
    )


class LabelUpdate(BaseSchema):
    name: str | None = Field(
        default=None,
        min_length=1,
        max_length=64,
    )
    color: str | None = Field(
        default=None,
        pattern=r"^#[0-9A-Fa-f]{6}$",
    )


class LabelRead(BaseSchema):
    id: int
    name: str
    color: str


# --------------------
# TASKS
# --------------------


class TaskCreate(BaseSchema):
    project_id: int
    assignee_id: int | None = None
    label_id: int | None = None

    title: str = Field(min_length=1, max_length=200)
    description: str = ""

    status: Literal["open", "in_progress", "done"] = "open"
    priority: Literal["low", "medium", "high"] = "medium"


class TaskUpdate(BaseSchema):
    project_id: int | None = None
    assignee_id: int | None = None
    label_id: int | None = None

    title: str | None = Field(
        default=None,
        min_length=1,
        max_length=200,
    )
    description: str | None = None

    status: Literal["open", "in_progress", "done"] | None = None
    priority: Literal["low", "medium", "high"] | None = None


class TaskRead(BaseSchema):
    id: int
    project_id: int
    assignee_id: int | None
    label_id: int | None

    title: str
    description: str
    status: str
    priority: str

    created_at: datetime
    updated_at: datetime


# --------------------
# COMMENTS
# --------------------


class CommentCreate(BaseSchema):
    task_id: int
    author_id: int
    body: str = Field(min_length=1)


class CommentUpdate(BaseSchema):
    body: str | None = Field(default=None, min_length=1)


class CommentRead(BaseSchema):
    id: int
    task_id: int
    author_id: int
    body: str
    created_at: datetime
