
from fastapi.testclient import TestClient
from app.main import app
from uuid import uuid4


client = TestClient(app)


def test_user_crud():
    email = f"{uuid4().hex}@example.com"

    # Создание пользователя
    create_response = client.post(
        "/v1/users",
        json={
            "email": email,
            "display_name": "Test User",
            "role": "operator"
        }
    )

    assert create_response.status_code == 201

    user_id = create_response.json()["id"]

    # Получение пользователя
    get_response = client.get(
        f"/v1/users/{user_id}"
    )

    assert get_response.status_code == 200
    assert get_response.json()["email"] == email

    # Изменение пользователя
    update_response = client.patch(
        f"/v1/users/{user_id}",
        json={
            "display_name": "Updated Test User"
        }
    )

    assert update_response.status_code == 200
    assert update_response.json()["display_name"] == "Updated Test User"

    # Удаление пользователя
    delete_response = client.delete(
        f"/v1/users/{user_id}"
    )

    assert delete_response.status_code == 204


def test_project_crud():
    project_name = f"Test Project {uuid4().hex[:8]}"

    # Создание проекта
    create_response = client.post(
        "/v1/projects",
        json={
            "name": project_name,
            "description": "Project for automated testing"
        }
    )

    assert create_response.status_code == 201

    project_id = create_response.json()["id"]

    # Получение проекта
    get_response = client.get(
        f"/v1/projects/{project_id}"
    )

    assert get_response.status_code == 200
    assert get_response.json()["name"] == project_name

    # Изменение проекта
    update_response = client.patch(
        f"/v1/projects/{project_id}",
        json={
            "name": f"{project_name} Updated"
        }
    )

    assert update_response.status_code == 200
    assert update_response.json()["name"] == f"{project_name} Updated"

    # Удаление проекта
    delete_response = client.delete(
        f"/v1/projects/{project_id}"
    )

    assert delete_response.status_code == 204

def test_project_deletion_cascades_to_tasks_and_comments():
    # Создаём пользователя
    user_response = client.post(
        "/v1/users",
        json={
            "email": f"{uuid4().hex}@example.com",
            "display_name": "Cascade Test User",
            "role": "operator",
        },
    )

    assert user_response.status_code == 201
    user_id = user_response.json()["id"]

    # Создаём проект
    project_response = client.post(
        "/v1/projects",
        json={
            "name": f"Cascade Test Project {uuid4().hex[:8]}",
            "description": "Project for cascade deletion test",
        },
    )

    assert project_response.status_code == 201
    project_id = project_response.json()["id"]

    # Создаём задачу внутри проекта
    task_response = client.post(
        "/v1/tasks",
        json={
            "project_id": project_id,
            "title": "Cascade Test Task",
            "description": "Task for cascade deletion test",
            "status": "open",
            "priority": "low",
        },
    )

    assert task_response.status_code == 201
    task_id = task_response.json()["id"]

    # Создаём комментарий к задаче
    comment_response = client.post(
        "/v1/comments",
        json={
            "task_id": task_id,
            "author_id": user_id,
            "body": "Comment for cascade deletion test",
        },
    )

    assert comment_response.status_code == 201
    comment_id = comment_response.json()["id"]

    # Удаляем проект
    delete_response = client.delete(
        f"/v1/projects/{project_id}"
    )

    assert delete_response.status_code == 204

    # Проверяем, что задача удалена вместе с проектом
    task_check_response = client.get(
        f"/v1/tasks/{task_id}"
    )

    assert task_check_response.status_code == 404

    # Проверяем, что комментарий удалён вместе с задачей
    comment_check_response = client.get(
        f"/v1/comments/{comment_id}"
    )

    assert comment_check_response.status_code == 404

    # Удаляем пользователя
    user_delete_response = client.delete(
        f"/v1/users/{user_id}"
    )

    assert user_delete_response.status_code == 204

