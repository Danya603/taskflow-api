
from fastapi.testclient import TestClient
from app.main import app
from uuid import uuid4


client = TestClient(app)


def test_project_crud():
    # Создаём проект
    project_response = client.post(
        "/v1/projects",
        json={
            "name": f"Test project {uuid4().hex[:8]}",
            "description": "Project for automated tests"
        }
    )

    assert project_response.status_code == 201
    project_id = project_response.json()["id"]

    # Получаем проект
    get_response = client.get(
        f"/v1/projects/{project_id}"
    )

    assert get_response.status_code == 200
    assert get_response.json()["description"] == "Project for automated tests"

    # Изменяем проект
    update_response = client.patch(
        f"/v1/projects/{project_id}",
        json={
            "description": "Updated project description"
        }
    )

    assert update_response.status_code == 200
    assert update_response.json()["description"] == "Updated project description"

    # Удаляем проект
    delete_response = client.delete(
        f"/v1/projects/{project_id}"
    )

    assert delete_response.status_code == 204

    # Проверяем, что проект удалён
    check_response = client.get(
        f"/v1/projects/{project_id}"
    )

    assert check_response.status_code == 404
