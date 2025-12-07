def test_credit_user(client, admin_token, normal_user):
    response = client.post(
        "/transactions/credit",
        json={"user_id": normal_user.id, "amount": 10, "reason": "Test"},
        headers={"Authorization": f"Bearer {admin_token}"}
    )
    assert response.status_code == 201


def test_purchase_success(client, admin_token, normal_user):
    # Create product
    product = client.post(
        "/products/",
        json={"name": "RedBull", "price": 2.0, "active": True},
        headers={"Authorization": f"Bearer {admin_token}"}
    ).json()

    # Credit enough
    client.post(
        "/transactions/credit",
        json={"user_id": normal_user.id, "amount": 5},
        headers={"Authorization": f"Bearer {admin_token}"}
    )

    response = client.post(
        "/transactions/purchase",
        json={"user_id": normal_user.id, "product_id": product["id"]},
        headers={"Authorization": f"Bearer {admin_token}"}
    )
    assert response.status_code == 201


def test_purchase_insufficient_funds(client, admin_token, normal_user):
    product = client.post(
        "/products/",
        json={"name": "Champagne", "price": 100.0, "active": True},
        headers={"Authorization": f"Bearer {admin_token}"}
    ).json()

    response = client.post(
        "/transactions/purchase",
        json={"user_id": normal_user.id, "product_id": product["id"]},
        headers={"Authorization": f"Bearer {admin_token}"}
    )
    assert response.status_code == 400  # ou 403 selon ton code
