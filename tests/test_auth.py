def test_login_unknown_user(client):
    response = client.post("/auth/login", json={
        "username": "unknown",
        "password": "xxx"
    })
    assert response.status_code == 401


def test_login_wrong_password(client, normal_user):
    response = client.post("/auth/login", json={
        "username": normal_user.username,
        "password": "WRONG"
    })
    assert response.status_code == 401


def test_login_success(client, normal_user):
    response = client.post("/auth/login", json={
        "username": normal_user.username,
        "password": "userpass"   # le mot de passe réel !
    })
    assert response.status_code == 200
    assert "access_token" in response.json()
