
from fastapi.testclient import TestClient
from app.main import app
from uuid import uuid4


client = TestClient(app)


def test_task_and_comment_filters():
    # Создаём пользователя
    user_response = client.post(
        "/v1/users",
        json={
            "email": f"{uuid4().hex[:8]}@example.com",
            "display_name": "Filter Test User",
            "role": "operator"
        }
    )

    assert user_response.status_code == 201
    user_id = user_response.json()["id"]

    # Создаём проект
    project_response = client.post(
        "/v1/projects",
        json={
            "name": f"Filter test {uuid4().hex[:8]}",
            "description": "Project for filter tests"
        }
    )

    assert project_response.status_code == 201
    project_id = project_response.json()["id"]

    # Создаём открытую задачу
    open_task_response = client.post(
        "/v1/tasks",
        json={
            "project_id": project_id,
            "title": "Open filter task",
            "status": "open",
            "priority": "low"
        }
    )

    assert open_task_response.status_code == 201
    open_task_id = open_task_response.json()["id"]

    # Создаём завершённую задачу
    done_task_response = client.post(
        "/v1/tasks",
        json={
            "project_id": project_id,
            "title": "Done filter task",
            "status": "done",
            "priority": "medium"
        }
    )

    assert done_task_response.status_code == 201
    done_task_id = done_task_response.json()["id"]

    # Фильтруем задачи по проекту и статусу
    tasks_response = client.get(
        f"/v1/tasks?project_id={project_id}&status=open"
    )

    assert tasks_response.status_code == 200

    tasks = tasks_response.json()

    assert any(task["id"] == open_task_id for task in tasks)
    assert all(task["status"] == "open" for task in tasks)
    assert all(task["project_id"] == project_id for task in tasks)

    # Создаём комментарий к открытой задаче
    comment_response = client.post(
        "/v1/comments",
        json={
            "task_id": open_task_id,
            "author_id": user_id,
            "body": "Comment for filter test"
        }
    )

    assert comment_response.status_code == 201

    # Фильтруем комментарии по задаче
    comments_response = client.get(
        f"/v1/comments?task_id={open_task_id}"
    )

    assert comments_response.status_code == 200

    comments = comments_response.json()

    assert len(comments) == 1
    assert comments[0]["task_id"] == open_task_id
    assert comments[0]["body"] == "Comment for filter test"

    # Удаляем проект. Его задачи и комментарии удалятся вместе с ним
    project_delete_response = client.delete(
        f"/v1/projects/{project_id}"
    )

    assert project_delete_response.status_code == 204

    # После удаления проекта удаляем пользователя
    user_delete_response = client.delete(
        f"/v1/users/{user_id}"
    )

    assert user_delete_response.status_code == 204
