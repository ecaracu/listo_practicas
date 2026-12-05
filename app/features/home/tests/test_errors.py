def test_405(client):
    response = client.get("/auth/logout")
    assert response.status_code == 405
    assert "Esa dirección no admite este método." in response.get_data(as_text=True)
    assert button("Volver al inicio") in response.get_data(as_text=True)