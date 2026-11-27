
from fastapi.testclient import TestClient
from app.main import app
from uuid import uuid4


client = TestClient(app)


def test_comment_crud():
    # Создаём пользователя
    user_response = client.post(
        "/v1/users",
        json={
            "email": f"{uuid4().hex[:8]}@example.com",
            "display_name": "Test Author",
            "role": "operator"
        }
    )

    assert user_response.status_code == 201
    user_id = user_response.json()["id"]

    # Создаём проект
    project_response = client.post(
        "/v1/projects",
        json={
            "name": f"Comment test {uuid4().hex[:8]}",
            "description": "Project for comment tests"
        }
    )

    assert project_response.status_code == 201
    project_id = project_response.json()["id"]

    # Создаём задачу
    task_response = client.post(
        "/v1/tasks",
        json={
            "project_id": project_id,
            "title": "Task for comment test",
            "description": "Test task",
            "status": "open",
            "priority": "low"
        }
    )

    assert task_response.status_code == 201
    task_id = task_response.json()["id"]

    # Создаём комментарий
    comment_response = client.post(
        "/v1/comments",
        json={
            "task_id": task_id,
            "author_id": user_id,
            "body": "First test comment"
        }
    )

    assert comment_response.status_code == 201
    comment_id = comment_response.json()["id"]

    # Получаем комментарий
    get_response = client.get(
        f"/v1/comments/{comment_id}"
    )

    assert get_response.status_code == 200
    assert get_response.json()["body"] == "First test comment"

    # Изменяем комментарий
    update_response = client.patch(
        f"/v1/comments/{comment_id}",
        json={
            "body": "Updated test comment"
        }
    )

    assert update_response.status_code == 200
    assert update_response.json()["body"] == "Updated test comment"

    # Удаляем комментарий
    delete_response = client.delete(
        f"/v1/comments/{comment_id}"
    )

    assert delete_response.status_code == 204

    # Проверяем, что комментарий удалён
    check_response = client.get(
        f"/v1/comments/{comment_id}"
    )

    assert check_response.status_code == 404

    # Удаляем задачу, проект и пользователя
    task_delete_response = client.delete(
        f"/v1/tasks/{task_id}"
    )
    assert task_delete_response.status_code == 204

    project_delete_response = client.delete(
        f"/v1/projects/{project_id}"
    )
    assert project_delete_response.status_code == 204

    user_delete_response = client.delete(
        f"/v1/users/{user_id}"
    )
    assert user_delete_response.status_code == 204
