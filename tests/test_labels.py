from fastapi.testclient import TestClient
from app.main import app
from uuid import uuid4


client = TestClient(app)


def test_label_crud():
    label_name = f"Test Label {uuid4().hex[:8]}"

    # Создание метки
    create_response = client.post(
        "/v1/labels",
        json={
            "name": label_name,
            "color": "#3B82F6"
        }
    )

    assert create_response.status_code == 201

    label_id = create_response.json()["id"]

    # Получение метки
    get_response = client.get(
        f"/v1/labels/{label_id}"
    )

    assert get_response.status_code == 200
    assert get_response.json()["name"] == label_name

    # Изменение метки
    update_response = client.patch(
        f"/v1/labels/{label_id}",
        json={
            "name": f"{label_name} Updated"
        }
    )

    assert update_response.status_code == 200
    assert update_response.json()["name"] == f"{label_name} Updated"

    # Удаление метки
    delete_response = client.delete(
        f"/v1/labels/{label_id}"
    )

    assert delete_response.status_code == 204