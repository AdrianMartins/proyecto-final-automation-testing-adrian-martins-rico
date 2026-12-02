from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CartPage(BasePage):
    """Representa la página del carrito de compras."""

    PRODUCTOS_CARRITO = (
        By.CSS_SELECTOR,
        ".cart_item .inventory_item_name"
    )

    CONTENEDOR_CARRITO = (By.ID, "cart_contents_container")
    TITULO = (By.CSS_SELECTOR, ".title")
    BOTON_CHECKOUT = (By.ID, "checkout")

    def esperar_carrito(self):
        """Espera que se cargue la página del carrito."""
        self.wait.until(EC.url_contains("/cart.html"))

        self.esperar_elemento_visible(self.CONTENEDOR_CARRITO)

    def obtener_productos(self):
        """Espera y devuelve los nombres de los productos del carrito."""
        self.esperar_carrito()

        elementos = self.wait.until(
            EC.presence_of_all_elements_located(self.PRODUCTOS_CARRITO)
        )

        return [
            elemento.text
            for elemento in elementos
        ]

    def contiene_producto(self, nombre_producto):
        """Comprueba si un producto está dentro del carrito."""
        return nombre_producto in self.obtener_productos()

    def iniciar_checkout(self):
        """Presiona el botón para iniciar el checkout."""
        self.esperar_carrito()
        self.hacer_click(self.BOTON_CHECKOUT)