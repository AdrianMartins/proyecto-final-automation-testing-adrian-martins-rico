import logging
import pytest

from utils.api_client import ApiClient


@pytest.fixture
def api_client():
    """Crea un cliente independiente para cada prueba."""
    cliente = ApiClient()

    yield cliente

    cliente.cerrar()


def test_obtener_post_existente(api_client):
    """Verifica que se pueda consultar un post mediante GET."""
    logging.info("Iniciando prueba API GET.")

    response = api_client.get("/posts/1")

    assert response.status_code == 200

    datos = response.json()

    assert isinstance(datos, dict)
    assert datos["userId"] == 1
    assert datos["id"] == 1
    assert datos["title"] != ""
    assert datos["body"] != ""

    logging.info(
        "GET validado correctamente. Post obtenido: %s",
        datos["id"]
    )


def test_crear_post(api_client):
    """Verifica la creación simulada de un post mediante POST."""
    logging.info("Iniciando prueba API POST.")

    nuevo_post = {
        "title": "Proyecto Final QA Automation",
        "body": "Prueba automatizada utilizando Python y Requests.",
        "userId": 1
    }

    response = api_client.post("/posts", nuevo_post)

    assert response.status_code == 201

    datos = response.json()

    assert datos["title"] == nuevo_post["title"]
    assert datos["body"] == nuevo_post["body"]
    assert datos["userId"] == nuevo_post["userId"]
    assert "id" in datos

    logging.info(
        "POST validado correctamente. ID devuelto: %s",
        datos["id"]
    )


def test_eliminar_post(api_client):
    """Verifica la respuesta de eliminación mediante DELETE."""
    logging.info("Iniciando prueba API DELETE.")

    response = api_client.delete("/posts/1")

    assert response.status_code == 200

    datos = response.json()

    assert isinstance(datos, dict)

    logging.info(
        "DELETE validado correctamente. Código HTTP: %s",
        response.status_code
    )