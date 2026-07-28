def test_register_success(client):
    resp = client.post("/api/v1/auth/register", json={
        "email": "user1@test.com", "full_name": "User One", "password": "Pass@123"
    })
    assert resp.status_code == 201
    assert resp.json()["data"]["email"] == "user1@test.com"

def test_register_duplicate_email(client):
    payload = {"email": "dup@test.com", "full_name": "Dup", "password": "Pass@123"}
    client.post("/api/v1/auth/register", json=payload)
    resp = client.post("/api/v1/auth/register", json=payload)
    assert resp.status_code == 409

def test_login_success(client):
    client.post("/api/v1/auth/register", json={"email": "log@test.com", "full_name": "Log", "password": "Pass@123"})
    resp = client.post("/api/v1/auth/login", json={"email": "log@test.com", "password": "Pass@123"})
    assert resp.status_code == 200
    assert "access_token" in resp.json()["data"]

def test_login_wrong_password(client):
    client.post("/api/v1/auth/register", json={"email": "wp@test.com", "full_name": "WP", "password": "Pass@123"})
    resp = client.post("/api/v1/auth/login", json={"email": "wp@test.com", "password": "wrong"})
    assert resp.status_code == 401

def test_protected_route_requires_token(client):
    resp = client.get("/api/v1/fleets")
    assert resp.status_code == 401
