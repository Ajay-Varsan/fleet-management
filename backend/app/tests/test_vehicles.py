import pytest

@pytest.fixture
def fleet_id(client, auth_headers):
    resp = client.post("/api/v1/fleets", json={"name": "VFleet", "location": "Chennai"}, headers=auth_headers)
    return resp.json()["data"]["id"]

def test_create_vehicle(client, auth_headers, fleet_id):
    resp = client.post("/api/v1/vehicles", json={
        "registration_number": "TN01AA0001", "manufacturer": "Tata", "model": "Ace",
        "year": 2022, "fuel_type": "Diesel", "capacity": 1000, "fleet_id": fleet_id
    }, headers=auth_headers)
    assert resp.status_code == 201
    assert resp.json()["data"]["status"] == "Available"

def test_duplicate_registration(client, auth_headers, fleet_id):
    payload = {"registration_number": "TN01AA0002", "manufacturer": "Tata", "model": "Ace",
               "year": 2022, "fuel_type": "Diesel", "capacity": 1000, "fleet_id": fleet_id}
    client.post("/api/v1/vehicles", json=payload, headers=auth_headers)
    resp = client.post("/api/v1/vehicles", json=payload, headers=auth_headers)
    assert resp.status_code == 409

def test_vehicle_invalid_fleet(client, auth_headers):
    resp = client.post("/api/v1/vehicles", json={
        "registration_number": "TN01AA0003", "manufacturer": "Tata", "model": "Ace",
        "year": 2022, "fuel_type": "Diesel", "capacity": 1000, "fleet_id": "bad-id"
    }, headers=auth_headers)
    assert resp.status_code == 404

def test_search_vehicle_by_registration(client, auth_headers, fleet_id):
    client.post("/api/v1/vehicles", json={
        "registration_number": "TN01AA0004", "manufacturer": "Tata", "model": "Ace",
        "year": 2022, "fuel_type": "Diesel", "capacity": 1000, "fleet_id": fleet_id
    }, headers=auth_headers)
    resp = client.get("/api/v1/vehicles?registration_number=TN01AA0004", headers=auth_headers)
    assert len(resp.json()["data"]) == 1
