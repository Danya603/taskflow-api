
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
