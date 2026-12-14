def login(client, username):
    response = client.post(
        "/api/auth/login",
        json={"username": username, "password": "test123"},
    )
    assert response.status_code == 200


def test_unauthenticated_access(client):
    assert client.get("/api/toys").status_code == 401
    assert client.get("/api/suppliers").status_code == 401


def test_finisher_data_isolation(client):
    login(client, "user1")

    response = client.get("/api/toys")
    assert response.status_code == 200

    toys = response.json()
    assert len(toys) == 1
    assert toys[0]["toy_id"] == "T1"

    assert client.get("/api/toys/T2").status_code == 404


def test_flag_and_unflag_supplier(client):
    login(client, "user1")

    assert client.get("/api/toys/T1").json()["is_affected"] is False

    response = client.put("/api/suppliers/S1/flag")
    assert response.status_code == 200

    toy = client.get("/api/toys/T1").json()
    assert toy["is_affected"] is True
    assert toy["parts"][0]["sources"][0]["is_flagged"] is True

    affected = client.get("/api/toys?affected=true").json()
    assert len(affected) == 1
    assert affected[0]["toy_id"] == "T1"

    response = client.delete("/api/suppliers/S1/flag")
    assert response.status_code == 200

    assert client.get("/api/toys/T1").json()["is_affected"] is False
    assert client.get("/api/toys?affected=true").json() == []


def test_supplier_flag_isolation(client):
    login(client, "user1")

    assert client.put("/api/suppliers/S1/flag").status_code == 200
    assert client.get("/api/toys/T1").json()["is_affected"] is True

    client.post("/api/auth/logout")
    login(client, "user2")

    assert client.get("/api/toys/T2").json()["is_affected"] is False
    assert client.get("/api/suppliers").json()[0]["is_flagged"] is False