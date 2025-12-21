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
    response = client.get("/destinations/9999")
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

def test_put_replace_destination():
    created = client.post("/destinations/", json={
        "name": "Test City",
        "country": "Testland",
        "category": "city",
        "estimated_cost": 800,
        "priority": 2,
        "visited": False
    }).json()
    dest_id = created["id"]

    new_payload = {
        "name": "Replaced City",
        "country": "Newland",
        "category": "city",
        "estimated_cost": 900,
        "priority": 3,
        "visited": True
    }
    put_resp = client.put(f"/destinations/{dest_id}", json=new_payload)
    assert put_resp.status_code == 200
    data = put_resp.json()
    assert data["name"] == "Replaced City"
    assert data["visited"] is True

def test_patch_update_destination():
    created = client.post("/destinations/", json={
        "name": "Patch City",
        "country": "Patchland",
        "category": "city",
        "estimated_cost": 600,
        "priority": 1,
        "visited": False
    }).json()
    dest_id = created["id"]

    patch_resp = client.patch(f"/destinations/{dest_id}", json={"priority": 5, "visited": True})
    assert patch_resp.status_code == 200
    data = patch_resp.json()
    assert data["priority"] == 5
    assert data["visited"] is True

def test_update_not_found():
    resp = client.put("/destinations/99999", json={
        "name": "Nope",
        "country": "Nowhere",
        "category": "city",
        "estimated_cost": 100,
        "priority": 1,
        "visited": False
    })
    assert resp.status_code == 404

def test_validation_error_on_create():
    resp = client.post("/destinations/", json={
        "name": "",
        "country": "X",
        "category": "city",
        "estimated_cost": -5,
        "priority": 10
    })
    assert resp.status_code == 422
