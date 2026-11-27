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


def test_tasks_filter_and_sort():
    response = client.get(
        "/v1/tasks",
        params={
            "skip": 0,
            "limit": 100,
            "sort_by": "created_at",
            "sort_order": "desc",
        },
    )

    assert response.status_code == 200

    tasks = response.json()

    assert isinstance(tasks, list)

    if len(tasks) > 1:
        assert tasks[0]["created_at"] >= tasks[1]["created_at"]


def test_tasks_filter_by_status_and_priority():
    # Создаём отдельный проект для теста
    project_response = client.post(
        "/v1/projects",
        json={
            "name": f"Filter Test Project {uuid4().hex[:8]}",
            "description": "Project for task filtering test"
        }
    )

    assert project_response.status_code == 201

    project_id = project_response.json()["id"]

    # Создаём задачу с открытым статусом и низким приоритетом
    task_response = client.post(
        "/v1/tasks",
        json={
            "project_id": project_id,
            "title": "Open Low Task",
            "description": "Test task",
            "status": "open",
            "priority": "low"
        }
    )

    assert task_response.status_code == 201

    task_id = task_response.json()["id"]

    # Получаем задачи с фильтрами
    response = client.get(
        "/v1/tasks",
        params={
            "status": "open",
            "priority": "low"
        }
    )

    assert response.status_code == 200

    tasks = response.json()

    assert any(
        task["id"] == task_id
        for task in tasks
    )

    # Удаляем тестовые данные
    delete_task_response = client.delete(
        f"/v1/tasks/{task_id}"
    )

    assert delete_task_response.status_code == 204

    delete_project_response = client.delete(
        f"/v1/projects/{project_id}"
    )

    assert delete_project_response.status_code == 204