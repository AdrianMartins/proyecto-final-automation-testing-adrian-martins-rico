import logging

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def acceder_al_catalogo(driver):
    """Inicia sesión y devuelve la página del catálogo."""
    login_page = LoginPage(driver)
    login_page.abrir()
    login_page.iniciar_sesion("standard_user", "secret_sauce")
    login_page.esperar_inventario()

    return InventoryPage(driver)


def test_catalogo_muestra_productos_y_elementos(driver):
    """Verifica que el catálogo muestre productos, menú y filtro."""
    logging.info("Iniciando prueba de visualización del catálogo.")

    inventory_page = acceder_al_catalogo(driver)

    assert inventory_page.obtener_titulo() == "Products"
    assert len(inventory_page.obtener_productos()) == 6
    assert inventory_page.menu_visible()
    assert inventory_page.filtro_visible()

    nombres = inventory_page.obtener_nombres_productos()

    assert "Sauce Labs Backpack" in nombres

    logging.info(
        "Catálogo verificado. Cantidad de productos: %s",
        len(nombres),
    )


def test_ordenamiento_productos_por_precio(driver):
    """Verifica que el filtro ordene los productos de menor a mayor precio."""
    logging.info("Iniciando prueba de ordenamiento por precio.")

    inventory_page = acceder_al_catalogo(driver)

    inventory_page.ordenar_productos("lohi")

    precios = inventory_page.obtener_precios()

    assert len(precios) == 6
    assert precios == sorted(precios)

    logging.info("Los productos se ordenaron por precio correctamente.")