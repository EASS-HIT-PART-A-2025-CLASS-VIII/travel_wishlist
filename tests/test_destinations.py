from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_destination():
    payload = {
        "name": "Kyoto",
        "country": "Japan",
        "category": "culture",
        "estimated_cost": 1500,
        "priority": 4,
        "visited": False,
        "notes": "Cherry blossom season"
    }
    response = client.post("/destinations/", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Kyoto"
    assert data["priority"] == 4
    assert "id" in data

def test_list_destinations():
    response = client.get("/destinations/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_get_not_found():
    response = client.get("/destinations/999")
    assert response.status_code == 404

def test_delete_destination():
    created = client.post("/destinations/", json={
        "name": "Rome",
        "country": "Italy",
        "category": "history",
        "estimated_cost": 1200,
        "priority": 3,
        "visited": False
    }).json()

    delete_resp = client.delete(f"/destinations/{created['id']}")
    assert delete_resp.status_code == 204

    get_resp = client.get(f"/destinations/{created['id']}")
    assert get_resp.status_code == 404
