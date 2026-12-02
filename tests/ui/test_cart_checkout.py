import logging

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def acceder_al_catalogo(driver):
    """Inicia sesión y devuelve la página del catálogo."""
    login_page = LoginPage(driver)
    login_page.abrir()
    login_page.iniciar_sesion("standard_user", "secret_sauce")
    login_page.esperar_inventario()

    return InventoryPage(driver)


def test_agregar_producto_al_carrito(driver):
    """Verifica que el producto agregado aparezca en el carrito."""
    logging.info("Iniciando prueba de agregado al carrito.")

    inventory_page = acceder_al_catalogo(driver)

    nombre_producto, precio_producto = (
        inventory_page.obtener_primer_producto()
    )

    inventory_page.agregar_primer_producto()

    assert inventory_page.obtener_contador_carrito() == "1"

    inventory_page.abrir_carrito()

    cart_page = CartPage(driver)

    assert cart_page.contiene_producto(nombre_producto)

    logging.info(
        "Producto agregado correctamente: %s - %s",
        nombre_producto,
        precio_producto,
    )


def test_completar_proceso_de_compra(driver):
    """Verifica el proceso completo de compra hasta la confirmación."""
    logging.info("Iniciando prueba de checkout completo.")

    inventory_page = acceder_al_catalogo(driver)

    inventory_page.agregar_primer_producto()
    inventory_page.abrir_carrito()

    cart_page = CartPage(driver)

    assert len(cart_page.obtener_productos()) == 1

    cart_page.iniciar_checkout()

    checkout_page = CheckoutPage(driver)

    checkout_page.completar_datos_personales(
        nombre="Adrian",
        apellido="Martins",
        codigo_postal="1825",
    )

    assert "/checkout-step-two.html" in checkout_page.obtener_url()

    checkout_page.finalizar_compra()

    mensaje = checkout_page.obtener_mensaje_confirmacion()

    assert mensaje == "Thank you for your order!"

    logging.info("Compra completada y confirmada correctamente.")