import logging
import time

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utils.funciones_saucedemo import (
    abrir_carrito,
    abrir_saucedemo,
    agregar_primer_producto_al_carrito,
    configurar_logging,
    guardar_captura,
    iniciar_navegador,
    obtener_contador_carrito,
    obtener_nombres_productos_del_carrito,
    obtener_primer_producto,
    realizar_login,
)


@pytest.fixture(autouse=True)
def preparar_prueba():
    """Configura los logs antes de cada prueba."""
    configurar_logging()


@pytest.fixture
def driver(request):
    """Crea un navegador nuevo para cada prueba y lo cierra al finalizar."""
    navegador = iniciar_navegador()

    yield navegador

    # Mantiene el navegador abierto 5 segundos al finalizar cada prueba
    # para poder visualizar el resultado.
    time.sleep(5)

    reporte = getattr(request.node, "rep_call", None)

    if reporte is not None and reporte.failed:
        nombre_prueba = request.node.name
        guardar_captura(
            navegador,
            f"{nombre_prueba}_fallo.png"
        )

    navegador.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Guarda el resultado de cada etapa del test."""
    resultado = yield
    reporte = resultado.get_result()
    setattr(item, "rep_" + call.when, reporte)


def test_login_exitoso(driver):
    """Verifica que un usuario válido pueda iniciar sesión correctamente."""
    logging.info("Iniciando prueba de login.")

    abrir_saucedemo(driver)
    realizar_login(driver)

    assert "/inventory.html" in driver.current_url
    assert driver.title == "Swag Labs"

    titulo = driver.find_element(By.CSS_SELECTOR, ".title")
    assert titulo.text == "Products"

    logging.info("Login exitoso. Se llegó al inventario correctamente.")


def test_navegacion_y_catalogo(driver):
    """Verifica título, productos, menú, filtro y datos del primer producto.
    También recorre el catálogo mediante scroll hasta el final de la página.
    """
    logging.info("Iniciando prueba de navegación y catálogo.")

    abrir_saucedemo(driver)
    realizar_login(driver)

    assert driver.title == "Swag Labs"
    assert "/inventory.html" in driver.current_url

    productos = driver.find_elements(By.CSS_SELECTOR, ".inventory_item")
    assert len(productos) > 0, "No se encontraron productos visibles."

    # Pausa antes de comenzar el recorrido del catálogo.
    time.sleep(2)

    logging.info("Iniciando recorrido del catálogo mediante scroll.")

    # Obtiene la altura total de la página.
    altura_total = driver.execute_script(
        "return document.body.scrollHeight;"
    )

    posicion_actual = 0

    # Recorre progresivamente la página hacia abajo.
    while posicion_actual < altura_total:
        posicion_actual += 400

        driver.execute_script(
            f"window.scrollTo(0, {posicion_actual});"
        )

        time.sleep(1)

        # Actualiza la altura por si la página cambia.
        altura_total = driver.execute_script(
            "return document.body.scrollHeight;"
        )

    logging.info("Se llegó al final del catálogo.")

    # Mantiene el navegador abajo durante unos segundos
    # para poder visualizar el final del catálogo.
    time.sleep(3)

    menu = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.ID, "react-burger-menu-btn")
        )
    )
    assert menu.is_displayed()

    filtro = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "product_sort_container")
        )
    )
    assert filtro.is_displayed()

    nombre, precio = obtener_primer_producto(driver)

    assert nombre != ""
    assert precio != ""

    print(f"Primer producto: {nombre}")
    print(f"Precio: {precio}")

    logging.info(
        "Primer producto: %s - Precio: %s",
        nombre,
        precio,
    )


def test_agregar_producto_al_carrito(driver):
    """Verifica que el primer producto pueda agregarse y aparezca en el carrito."""
    logging.info("Iniciando prueba de carrito.")

    abrir_saucedemo(driver)
    realizar_login(driver)

    nombre_producto, precio_producto = obtener_primer_producto(driver)

    agregar_primer_producto_al_carrito(driver)

    contador = obtener_contador_carrito(driver)
    assert contador == "1"

    abrir_carrito(driver)

    productos_carrito = obtener_nombres_productos_del_carrito(driver)

    assert nombre_producto in productos_carrito

    print(f"Producto agregado: {nombre_producto}")
    print(f"Precio del producto: {precio_producto}")

    logging.info(
        "Producto agregado correctamente al carrito: %s - %s",
        nombre_producto,
        precio_producto,
    )