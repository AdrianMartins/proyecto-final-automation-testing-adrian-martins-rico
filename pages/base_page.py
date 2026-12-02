from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    """Clase base con operaciones comunes para todas las páginas."""

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def esperar_elemento_visible(self, locator):
        """Espera hasta que un elemento sea visible."""
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    def esperar_elemento_clickable(self, locator):
        """Espera hasta que un elemento se pueda pulsar."""
        return self.wait.until(
            EC.element_to_be_clickable(locator)
        )

    def hacer_click(self, locator):
        """Espera y hace clic sobre un elemento."""
        elemento = self.esperar_elemento_clickable(locator)
        elemento.click()
        return elemento

    def escribir(self, locator, texto):
        """Limpia un campo y escribe el texto indicado."""
        elemento = self.esperar_elemento_visible(locator)
        elemento.clear()
        elemento.send_keys(texto)
        return elemento

    def obtener_texto(self, locator):
        """Obtiene el texto visible de un elemento."""
        return self.esperar_elemento_visible(locator).text

    def obtener_url(self):
        """Devuelve la URL actual del navegador."""
        return self.driver.current_url