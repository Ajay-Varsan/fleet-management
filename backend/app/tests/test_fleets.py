def test_create_fleet(client, auth_headers):
    resp = client.post("/api/v1/fleets", json={"name": "Fleet A", "location": "Chennai"}, headers=auth_headers)
    assert resp.status_code == 201
    assert resp.json()["data"]["name"] == "Fleet A"

def test_list_fleets(client, auth_headers):
    client.post("/api/v1/fleets", json={"name": "Fleet B", "location": "Chennai"}, headers=auth_headers)
    resp = client.get("/api/v1/fleets", headers=auth_headers)
    assert resp.status_code == 200
    assert len(resp.json()["data"]) >= 1

def test_get_fleet_not_found(client, auth_headers):
    resp = client.get("/api/v1/fleets/nonexistent-id", headers=auth_headers)
    assert resp.status_code == 404

def test_update_fleet(client, auth_headers):
    create = client.post("/api/v1/fleets", json={"name": "Fleet C", "location": "Chennai"}, headers=auth_headers)
    fleet_id = create.json()["data"]["id"]
    resp = client.put(f"/api/v1/fleets/{fleet_id}", json={"location": "Bengaluru"}, headers=auth_headers)
    assert resp.status_code == 200
    assert resp.json()["data"]["location"] == "Bengaluru"

def test_delete_fleet(client, auth_headers):
    create = client.post("/api/v1/fleets", json={"name": "Fleet D", "location": "Chennai"}, headers=auth_headers)
    fleet_id = create.json()["data"]["id"]
    resp = client.delete(f"/api/v1/fleets/{fleet_id}", headers=auth_headers)
    assert resp.status_code == 200
