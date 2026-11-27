
from fastapi.testclient import TestClient
from app.main import app
from uuid import uuid4


client = TestClient(app)


def test_task_crud():
    # Создаём отдельный проект для теста
    project_response = client.post(
        "/v1/projects",
        json={
            "name": f"Test project {uuid4().hex[:8]}",
            "description": "Project for automated tests"
        }
    )

    assert project_response.status_code == 201

    project_id = project_response.json()["id"]

    # Создаём задачу
    task_response = client.post(
        "/v1/tasks",
        json={
            "project_id": project_id,
            "title": "Test task",
            "description": "Task for automated tests",
            "status": "open",
            "priority": "low"
        }
    )

    assert task_response.status_code == 201

    task_id = task_response.json()["id"]

    # Получаем задачу по ID
    get_response = client.get(f"/v1/tasks/{task_id}")

    assert get_response.status_code == 200
    assert get_response.json()["title"] == "Test task"

    # Изменяем задачу
    update_response = client.patch(
        f"/v1/tasks/{task_id}",
        json={
            "title": "Updated test task"
        }
    )

    assert update_response.status_code == 200
    assert update_response.json()["title"] == "Updated test task"

    # Удаляем задачу
    delete_response = client.delete(f"/v1/tasks/{task_id}")

    assert delete_response.status_code == 204

    # Проверяем, что задача действительно удалена
    check_response = client.get(f"/v1/tasks/{task_id}")

    assert check_response.status_code == 404

    # Удаляем проект, созданный для теста
    project_delete_response = client.delete(
        f"/v1/projects/{project_id}"
    )

    assert project_delete_response.status_code == 204
