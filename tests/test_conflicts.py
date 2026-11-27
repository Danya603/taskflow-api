
from fastapi.testclient import TestClient
from app.main import app
from uuid import uuid4


client = TestClient(app)


def test_duplicate_user_email_returns_409():
    email = f"{uuid4().hex}@example.com"

    first_response = client.post(
        "/v1/users",
        json={
            "email": email,
            "display_name": "Conflict Test",
            "role": "operator"
        }
    )

    assert first_response.status_code == 201

    second_response = client.post(
        "/v1/users",
        json={
            "email": email,
            "display_name": "Duplicate User",
            "role": "operator"
        }
    )

    assert second_response.status_code == 409

    # Удаляем пользователя, созданного тестом
    user_id = first_response.json()["id"]

    delete_response = client.delete(
        f"/v1/users/{user_id}"
    )

    assert delete_response.status_code == 204
