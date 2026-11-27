
from fastapi.testclient import TestClient
from app.main import app
from uuid import uuid4


client = TestClient(app)


def test_label_crud():
    # Создаём метку
    label_response = client.post(
        "/v1/labels",
        json={
            "name": f"Test label {uuid4().hex[:8]}",
            "color": "#3B82F6"
        }
    )

    assert label_response.status_code == 201
    label_id = label_response.json()["id"]

    # Получаем метку
    get_response = client.get(
        f"/v1/labels/{label_id}"
    )

    assert get_response.status_code == 200
    assert get_response.json()["color"] == "#3B82F6"

    # Изменяем метку
    update_response = client.patch(
        f"/v1/labels/{label_id}",
        json={
            "name": "Updated test label"
        }
    )

    assert update_response.status_code == 200
    assert update_response.json()["name"] == "Updated test label"

    # Удаляем метку
    delete_response = client.delete(
        f"/v1/labels/{label_id}"
    )

    assert delete_response.status_code == 204

    # Проверяем, что метка удалена
    check_response = client.get(
        f"/v1/labels/{label_id}"
    )

    assert check_response.status_code == 404
