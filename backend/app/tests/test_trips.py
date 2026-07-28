import pytest
from datetime import datetime

@pytest.fixture
def setup_data(client, auth_headers):
    fleet = client.post("/api/v1/fleets", json={"name": "TFleet", "location": "Chennai"}, headers=auth_headers).json()["data"]
    vehicle = client.post("/api/v1/vehicles", json={
        "registration_number": "TN01TR0001", "manufacturer": "Tata", "model": "Ace",
        "year": 2022, "fuel_type": "Diesel", "capacity": 1000, "fleet_id": fleet["id"]
    }, headers=auth_headers).json()["data"]
    driver = client.post("/api/v1/drivers", json={
        "name": "Trip Driver", "phone": "9000000000", "license_number": "TLIC001", "years_of_experience": 4
    }, headers=auth_headers).json()["data"]
    return fleet, vehicle, driver

def test_create_trip(client, auth_headers, setup_data):
    fleet, vehicle, driver = setup_data
    resp = client.post("/api/v1/trips", json={
        "fleet_id": fleet["id"], "vehicle_id": vehicle["id"], "driver_id": driver["id"],
        "source": "Chennai", "destination": "Madurai",
        "start_date": datetime(2026, 8, 1).isoformat(), "distance": 450
    }, headers=auth_headers)
    assert resp.status_code == 201
    assert resp.json()["data"]["status"] == "Scheduled"

def test_trip_vehicle_fleet_mismatch(client, auth_headers, setup_data):
    fleet, vehicle, driver = setup_data
    other_fleet = client.post("/api/v1/fleets", json={"name": "OtherFleet", "location": "X"}, headers=auth_headers).json()["data"]
    resp = client.post("/api/v1/trips", json={
        "fleet_id": other_fleet["id"], "vehicle_id": vehicle["id"], "driver_id": driver["id"],
        "source": "A", "destination": "B", "start_date": datetime(2026, 8, 1).isoformat(), "distance": 100
    }, headers=auth_headers)
    assert resp.status_code == 422

def test_one_ongoing_trip_per_driver(client, auth_headers, setup_data):
    fleet, vehicle, driver = setup_data
    t1 = client.post("/api/v1/trips", json={
        "fleet_id": fleet["id"], "vehicle_id": vehicle["id"], "driver_id": driver["id"],
        "source": "A", "destination": "B", "start_date": datetime(2026, 8, 1).isoformat(), "distance": 100
    }, headers=auth_headers).json()["data"]
    client.put(f"/api/v1/trips/{t1['id']}", json={"status": "Ongoing"}, headers=auth_headers)

    vehicle2 = client.post("/api/v1/vehicles", json={
        "registration_number": "TN01TR0002", "manufacturer": "Tata", "model": "Ace",
        "year": 2022, "fuel_type": "Diesel", "capacity": 1000, "fleet_id": fleet["id"]
    }, headers=auth_headers).json()["data"]

    t2 = client.post("/api/v1/trips", json={
        "fleet_id": fleet["id"], "vehicle_id": vehicle2["id"], "driver_id": driver["id"],
        "source": "A", "destination": "B", "start_date": datetime(2026, 8, 2).isoformat(), "distance": 100
    }, headers=auth_headers).json()["data"]
    resp = client.put(f"/api/v1/trips/{t2['id']}", json={"status": "Ongoing"}, headers=auth_headers)
    assert resp.status_code == 422

def test_vehicle_status_updates_on_trip_start(client, auth_headers, setup_data):
    fleet, vehicle, driver = setup_data
    trip = client.post("/api/v1/trips", json={
        "fleet_id": fleet["id"], "vehicle_id": vehicle["id"], "driver_id": driver["id"],
        "source": "A", "destination": "B", "start_date": datetime(2026, 8, 1).isoformat(), "distance": 100
    }, headers=auth_headers).json()["data"]
    client.put(f"/api/v1/trips/{trip['id']}", json={"status": "Ongoing"}, headers=auth_headers)
    v = client.get(f"/api/v1/vehicles/{vehicle['id']}", headers=auth_headers).json()["data"]
    assert v["status"] == "In Trip"
