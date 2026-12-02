from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    """Representa las páginas del proceso de compra de SauceDemo."""

    CAMPO_NOMBRE = (By.ID, "first-name")
    CAMPO_APELLIDO = (By.ID, "last-name")
    CAMPO_CODIGO_POSTAL = (By.ID, "postal-code")
    BOTON_CONTINUAR = (By.ID, "continue")
    BOTON_FINALIZAR = (By.ID, "finish")
    TITULO_RESUMEN = (By.CSS_SELECTOR, ".title")
    MENSAJE_CONFIRMACION = (By.CSS_SELECTOR, ".complete-header")

    def completar_datos_personales(self, nombre, apellido, codigo_postal):
        """Completa los datos requeridos para el envío."""
        self.escribir(self.CAMPO_NOMBRE, nombre)
        self.escribir(self.CAMPO_APELLIDO, apellido)
        self.escribir(self.CAMPO_CODIGO_POSTAL, codigo_postal)
        self.hacer_click(self.BOTON_CONTINUAR)

    def finalizar_compra(self):
        """Confirma la compra desde el resumen del pedido."""
        self.esperar_elemento_clickable(self.BOTON_FINALIZAR)
        self.hacer_click(self.BOTON_FINALIZAR)

        self.wait.until(
            EC.url_contains("/checkout-complete.html")
        )

    def obtener_mensaje_confirmacion(self):
        """Devuelve el mensaje que confirma la compra."""
        return self.obtener_texto(self.MENSAJE_CONFIRMACION)