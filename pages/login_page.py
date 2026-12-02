from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class LoginPage(BasePage):
    """Representa la página de inicio de sesión de SauceDemo."""

    URL = "https://www.saucedemo.com/"

    CAMPO_USUARIO = (By.ID, "user-name")
    CAMPO_PASSWORD = (By.ID, "password")
    BOTON_LOGIN = (By.ID, "login-button")
    MENSAJE_ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def abrir(self):
        """Abre la página de inicio de sesión."""
        self.driver.get(self.URL)
        self.esperar_elemento_visible(self.CAMPO_USUARIO)

    def iniciar_sesion(self, usuario, password):
        """Intenta iniciar sesión con las credenciales recibidas."""
        self.escribir(self.CAMPO_USUARIO, usuario)
        self.escribir(self.CAMPO_PASSWORD, password)
        self.hacer_click(self.BOTON_LOGIN)

    def obtener_mensaje_error(self):
        """Devuelve el mensaje de error del inicio de sesión."""
        return self.obtener_texto(self.MENSAJE_ERROR)

    def esperar_inventario(self):
        """Espera que el login lleve al catálogo."""
        return self.wait.until(
            EC.url_contains("/inventory.html")
        )