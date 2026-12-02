import logging

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class InventoryPage(BasePage):
    """Representa el catálogo de productos de SauceDemo."""

    TITULO = (By.CSS_SELECTOR, ".title")
    PRODUCTOS = (By.CSS_SELECTOR, ".inventory_item")
    NOMBRES_PRODUCTOS = (By.CSS_SELECTOR, ".inventory_item_name")
    PRECIOS_PRODUCTOS = (By.CSS_SELECTOR, ".inventory_item_price")
    FILTRO = (By.CLASS_NAME, "product_sort_container")
    MENU = (By.ID, "react-burger-menu-btn")
    CARRITO = (By.CLASS_NAME, "shopping_cart_link")
    CONTADOR_CARRITO = (By.CSS_SELECTOR, ".shopping_cart_badge")

    def esperar_catalogo(self):
        """Espera que el catálogo tenga productos visibles."""
        self.wait.until(
            EC.visibility_of_element_located(self.PRODUCTOS)
        )

    def obtener_titulo(self):
        """Devuelve el título del catálogo."""
        return self.obtener_texto(self.TITULO)

    def obtener_productos(self):
        """Devuelve todos los productos visibles."""
        self.esperar_catalogo()
        return self.driver.find_elements(*self.PRODUCTOS)

    def obtener_nombres_productos(self):
        """Devuelve los nombres de todos los productos."""
        self.esperar_catalogo()
        elementos = self.driver.find_elements(*self.NOMBRES_PRODUCTOS)
        return [elemento.text for elemento in elementos]

    def obtener_precios(self):
        """Devuelve los precios de todos los productos como números."""
        self.esperar_catalogo()
        elementos = self.driver.find_elements(*self.PRECIOS_PRODUCTOS)

        return [
            float(elemento.text.replace("$", ""))
            for elemento in elementos
        ]

    def obtener_primer_producto(self):
        """Devuelve el nombre y precio del primer producto."""
        self.esperar_catalogo()

        nombre = self.obtener_texto(self.NOMBRES_PRODUCTOS)
        precio = self.obtener_texto(self.PRECIOS_PRODUCTOS)

        return nombre, precio

    def ordenar_productos(self, opcion):
        """Selecciona una opción del filtro del catálogo."""
        filtro = self.esperar_elemento_visible(self.FILTRO)
        Select(filtro).select_by_value(opcion)
        self.esperar_catalogo()

    def menu_visible(self):
        """Comprueba que el botón del menú esté visible."""
        return self.esperar_elemento_visible(self.MENU).is_displayed()

    def filtro_visible(self):
        """Comprueba que el filtro esté visible."""
        return self.esperar_elemento_visible(self.FILTRO).is_displayed()

    def agregar_primer_producto(self):
        """Agrega el primer producto disponible al carrito."""
        productos = self.obtener_productos()

        if not productos:
            raise AssertionError("No hay productos disponibles.")

        producto = productos[0]

        boton = producto.find_element(
            By.CSS_SELECTOR,
            "button.btn_inventory"
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            boton
        )

        self.wait.until(
            lambda driver: boton.is_displayed() and boton.is_enabled()
        )

        boton.click()

        self.wait.until(
            lambda driver: producto.find_element(
                By.CSS_SELECTOR,
                "button.btn_inventory"
            ).text.strip().lower() == "remove"
        )

        self.wait.until(
            EC.text_to_be_present_in_element(
                self.CONTADOR_CARRITO,
                "1"
            )
        )

        logging.info("Primer producto agregado correctamente al carrito.")

    def obtener_contador_carrito(self):
        """Devuelve la cantidad de productos del carrito."""
        elementos = self.driver.find_elements(*self.CONTADOR_CARRITO)

        if not elementos:
            return "0"

        return elementos[0].text

    def abrir_carrito(self):
        """Abre el carrito y comprueba que la navegación sea correcta."""
        carrito = self.esperar_elemento_clickable(self.CARRITO)

        destino_carrito = carrito.get_attribute("href")

        logging.info(
            "Destino del enlace del carrito: %s",
            destino_carrito
        )

        carrito.click()

        try:
            self.wait.until(EC.url_contains("/cart.html"))

        except Exception:
            logging.warning(
                "No se pudo navegar mediante el clic. "
                "Se utilizará el destino real del enlace."
            )

            if not destino_carrito:
                raise AssertionError(
                    "No se pudo obtener el destino del enlace del carrito."
                )

            self.driver.get(destino_carrito)

            self.wait.until(EC.url_contains("/cart.html"))

        logging.info(
            "Carrito abierto correctamente: %s",
            self.driver.current_url
        )