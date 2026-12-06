from app.features.auth import services

def test_dni_valido(client):
    response = client.post(
        "/auth/register",
        data={
            "name": "Luis",
            "email": "luis@example.com",
            "password": "secreto123",
            "confirm": "secreto123",
            "dni": "12345678Z"  
        },
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert "Tu cuenta se ha creado" in response.get_data(as_text=True)
    assert services.get_user_by_email("luis@example.com") is not None

def test_dni_letra_incorrecta(client):
    response = client.post(
        "/auth/register",
        data={
            "name": "Luis",
            "email": "luis@example.com",
            "password": "secreto123",
            "confirm": "secreto123",
            "dni": "12345678A",  
        },
        follow_redirects=True,
    )
    assert response.status_code == 200
    assert "La letra del DNI no es correcta." in response.get_data(as_text=True)

def test_dni_formato_incorrecto(client):
    response = client.post(
        "/auth/register",
        data={
            "name": "Luis",
            "email": "luis@example.com",
            "password": "secreto123",
            "confirm": "secreto123",
            "dni": "1234A678",
        },
        follow_redirects=True,
    )
    assert response.status_code == 200
    assert "Escribe ocho dígitos y una letra mayúscula." in response.get_data(as_text=True)
