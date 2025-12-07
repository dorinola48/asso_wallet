def test_admin_create_product(client, admin_token):
    response = client.post(
        "/products/",
        json={"name": "Coca", "price": 2.0, "active": True},
        headers={"Authorization": f"Bearer {admin_token}"}
    )
    assert response.status_code == 201
    assert response.json()["name"] == "Coca"


def test_non_admin_create_product_forbidden(client, user_token):
    response = client.post(
        "/products/",
        json={"name": "IcedTea", "price": 2.5, "active": True},
        headers={"Authorization": f"Bearer {user_token}"}
    )
    assert response.status_code == 403


def test_list_active_products(client, admin_token):
    # Create two products
    client.post(
        "/products/",
        json={"name": "Coca", "price": 2.0, "active": True},
        headers={"Authorization": f"Bearer {admin_token}"}
    )
    client.post(
        "/products/",
        json={"name": "Fanta", "price": 2.0, "active": True},
        headers={"Authorization": f"Bearer {admin_token}"}
    )

    response = client.get("/products/")
    assert response.status_code == 200
    assert len(response.json()) == 2
