
from fastapi.testclient import TestClient
from app.main import app
from uuid import uuid4


client = TestClient(app)


def test_user_crud():
    # Создаём пользователя
    user_response = client.post(
        "/v1/users",
        json={
            "email": f"{uuid4().hex[:8]}@example.com",
            "display_name": "Test User",
            "role": "operator"
        }
    )

    assert user_response.status_code == 201
    user_id = user_response.json()["id"]

    # Получаем пользователя
    get_response = client.get(
        f"/v1/users/{user_id}"
    )

    assert get_response.status_code == 200
    assert get_response.json()["display_name"] == "Test User"

    # Изменяем пользователя
    update_response = client.patch(
        f"/v1/users/{user_id}",
        json={
            "display_name": "Updated Test User"
        }
    )

    assert update_response.status_code == 200
    assert update_response.json()["display_name"] == "Updated Test User"

    # Удаляем пользователя
    delete_response = client.delete(
        f"/v1/users/{user_id}"
    )

    assert delete_response.status_code == 204

    # Проверяем, что пользователь удалён
    check_response = client.get(
        f"/v1/users/{user_id}"
    )

    assert check_response.status_code == 404
