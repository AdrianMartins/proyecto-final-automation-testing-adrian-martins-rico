import json
import logging
from pathlib import Path

import pytest

from pages.login_page import LoginPage


RUTA_DATOS = (
    Path(__file__).resolve().parents[2]
    / "data"
    / "login_data.json"
)


with open(RUTA_DATOS, "r", encoding="utf-8") as archivo:
    DATOS_LOGIN = json.load(archivo)


def test_login_exitoso(driver):
    """Verifica el inicio de sesión con credenciales válidas."""
    logging.info("Iniciando prueba de login exitoso.")

    login_page = LoginPage(driver)
    login_page.abrir()

    credenciales = DATOS_LOGIN["credenciales_validas"]

    login_page.iniciar_sesion(
        credenciales["usuario"],
        credenciales["password"],
    )

    assert login_page.esperar_inventario()
    assert "/inventory.html" in login_page.obtener_url()

    logging.info("Login exitoso. Se accedió al inventario.")


@pytest.mark.parametrize(
    "caso",
    DATOS_LOGIN["casos_login_negativo"],
    ids=lambda caso: caso["descripcion"],
)
def test_login_fallido(driver, caso):
    """Verifica que el sistema rechace credenciales incorrectas."""
    logging.info(
        "Iniciando prueba negativa de login: %s",
        caso["descripcion"],
    )

    login_page = LoginPage(driver)
    login_page.abrir()

    login_page.iniciar_sesion(
        caso["usuario"],
        caso["password"],
    )

    mensaje = login_page.obtener_mensaje_error()

    assert "Epic sadface" in mensaje
    assert "/inventory.html" not in login_page.obtener_url()

    logging.info(
        "Login rechazado correctamente: %s",
        caso["descripcion"],
    )