import logging
import requests


class ApiClient:
    """Cliente para centralizar las peticiones a la API."""

    BASE_URL = "https://jsonplaceholder.typicode.com"

    def __init__(self, timeout=15):
        self.session = requests.Session()
        self.timeout = timeout

    def get(self, endpoint):
        """Realiza una petición GET."""
        url = f"{self.BASE_URL}{endpoint}"

        logging.info("GET %s", url)

        response = self.session.get(
            url,
            timeout=self.timeout
        )

        logging.info(
            "GET finalizado. Código HTTP: %s",
            response.status_code
        )

        return response

    def post(self, endpoint, data):
        """Realiza una petición POST con contenido JSON."""
        url = f"{self.BASE_URL}{endpoint}"

        logging.info("POST %s - Datos: %s", url, data)

        response = self.session.post(
            url,
            json=data,
            timeout=self.timeout
        )

        logging.info(
            "POST finalizado. Código HTTP: %s",
            response.status_code
        )

        return response

    def delete(self, endpoint):
        """Realiza una petición DELETE."""
        url = f"{self.BASE_URL}{endpoint}"

        logging.info("DELETE %s", url)

        response = self.session.delete(
            url,
            timeout=self.timeout
        )

        logging.info(
            "DELETE finalizado. Código HTTP: %s",
            response.status_code
        )

        return response

    def cerrar(self):
        """Cierra la sesión HTTP."""
        self.session.close()