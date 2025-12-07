def test_create_user_success(client, admin_token):
    response = client.post(
        "/users/",
        json={"username": "bob", "password": "123"},
        headers={"Authorization": f"Bearer {admin_token}"}
    )
    assert response.status_code == 201
    assert response.json()["username"] == "bob"


def test_create_user_duplicate(client, admin_token):
    # First creation
    client.post(
        "/users/",
        json={"username": "dup", "password": "123"},
        headers={"Authorization": f"Bearer {admin_token}"}
    )

    # Second creation failing
    response = client.post(
        "/users/",
        json={"username": "dup", "password": "123"},
        headers={"Authorization": f"Bearer {admin_token}"}
    )
    assert response.status_code == 409


def test_get_user_not_found(client, admin_token):
    response = client.get("/users/404", headers={"Authorization": f"Bearer {admin_token}"})
    assert response.status_code == 404
