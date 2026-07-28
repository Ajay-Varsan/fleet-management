def test_create_driver(client, auth_headers):
    resp = client.post("/api/v1/drivers", json={
        "name": "Ravi", "phone": "9999999999", "license_number": "LIC001", "years_of_experience": 5
    }, headers=auth_headers)
    assert resp.status_code == 201
    assert resp.json()["data"]["status"] == "Available"

def test_duplicate_license(client, auth_headers):
    payload = {"name": "Ravi", "phone": "9999999999", "license_number": "LIC002", "years_of_experience": 5}
    client.post("/api/v1/drivers", json=payload, headers=auth_headers)
    resp = client.post("/api/v1/drivers", json=payload, headers=auth_headers)
    assert resp.status_code == 409

def test_search_driver_by_name(client, auth_headers):
    client.post("/api/v1/drivers", json={
        "name": "Suresh Kumar", "phone": "8888888888", "license_number": "LIC003", "years_of_experience": 3
    }, headers=auth_headers)
    resp = client.get("/api/v1/drivers?name=Suresh", headers=auth_headers)
    assert len(resp.json()["data"]) == 1

def test_delete_driver(client, auth_headers):
    create = client.post("/api/v1/drivers", json={
        "name": "Temp", "phone": "7777777777", "license_number": "LIC004", "years_of_experience": 1
    }, headers=auth_headers)
    driver_id = create.json()["data"]["id"]
    resp = client.delete(f"/api/v1/drivers/{driver_id}", headers=auth_headers)
    assert resp.status_code == 200
